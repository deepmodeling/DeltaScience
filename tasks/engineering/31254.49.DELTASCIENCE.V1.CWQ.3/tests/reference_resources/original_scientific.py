#!/usr/bin/env python3
"""Frozen hidden evaluator for 31254.49.DELTASCIENCE.V1.CWQ.3.

The score is a pure weighted sum. Scientific dependencies invalidate only
declared consumers; there are no score caps, clipping rules, or remapping.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
from scipy.spatial import cKDTree


PRODUCTION_SPECS = [
    {"id": "ar_3p33", "N": 37500, "small": 18750, "large": 18750, "dims": (50.0, 50.0, 15.0)},
    {"id": "ar_2p00", "N": 13500, "small": 6750, "large": 6750, "dims": (30.0, 30.0, 15.0)},
    {"id": "ar_1p00", "N": 3376, "small": 1688, "large": 1688, "dims": (15.0, 15.0, 15.0)},
]

QA_SPECS = [
    {"id": "qa_3p00", "N": 8, "small": 4, "large": 4, "dims": (12.0, 4.0, 4.0)},
    {"id": "qa_2p00", "N": 8, "small": 4, "large": 4, "dims": (8.0, 4.0, 4.0)},
    {"id": "qa_1p00", "N": 8, "small": 4, "large": 4, "dims": (4.0, 4.0, 4.0)},
]

REQUIRED_FILES = ("run_manifest.json", "response_states.npz", "shear_moduli.csv", "relations.json")
CSV_COLUMNS = (
    "condition_id", "state_id", "N", "Lx", "Ly", "Lz", "ratio_Lx_Lz",
    "B_xz", "C_xz", "mu_xz", "B_xy", "C_xy", "mu_xy",
)
MODES = ("xz", "xy")
EXPECTED_UNITS = {"length": "sigma_ss", "energy": "epsilon", "modulus": "epsilon/sigma_ss^3"}
HEX64 = set("0123456789abcdef")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def canonical_state_id(positions: np.ndarray, types: np.ndarray, box: np.ndarray) -> str:
    digest = hashlib.sha256()
    digest.update(np.asarray(positions, dtype="<f8", order="C").tobytes(order="C"))
    digest.update(np.asarray(types, dtype=np.int8, order="C").tobytes(order="C"))
    digest.update(np.asarray(box, dtype="<f8", order="C").tobytes(order="C"))
    return digest.hexdigest()


def is_hex64(value: Any) -> bool:
    return isinstance(value, str) and len(value) == 64 and set(value) <= HEX64


def finite_array(value: np.ndarray) -> bool:
    return np.issubdtype(value.dtype, np.number) and bool(np.isfinite(value).all())


def potential_coefficients() -> np.ndarray:
    xm = 2.0 ** (1.0 / 6.0)
    xc = 2.5

    def basis(x: float, derivative: int) -> np.ndarray:
        if derivative == 0:
            return np.array([x**-12, -x**-6, 1.0, x**2, x**4, x**6], dtype=float)
        if derivative == 1:
            return np.array([-12*x**-13, 6*x**-7, 0.0, 2*x, 4*x**3, 6*x**5], dtype=float)
        return np.array([156*x**-14, -42*x**-8, 0.0, 2.0, 12*x**2, 30*x**4], dtype=float)

    target = np.array([
        4.0 * (xm**-12 - xm**-6),
        4.0 * (-12*xm**-13 + 6*xm**-7),
        4.0 * (156*xm**-14 - 42*xm**-8),
        0.0, 0.0, 0.0,
    ])
    matrix = np.vstack([basis(xm, 0), basis(xm, 1), basis(xm, 2), basis(xc, 0), basis(xc, 1), basis(xc, 2)])
    return np.linalg.solve(matrix, target)


POTENTIAL_COEFF = potential_coefficients()


def pair_sigma(type_i: np.ndarray, type_j: np.ndarray) -> np.ndarray:
    result = np.full(type_i.shape, 1.18, dtype=float)
    result[(type_i == 1) & (type_j == 1)] = 1.0
    result[(type_i == 2) & (type_j == 2)] = 1.4
    return result


def pair_energy_derivative(r: np.ndarray, sigma: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    x = r / sigma
    xm = 2.0 ** (1.0 / 6.0)
    xc = 2.5
    energy = np.zeros_like(x)
    dphidx = np.zeros_like(x)
    lower = x <= xm
    middle = (x > xm) & (x < xc)
    if np.any(lower):
        xl = x[lower]
        energy[lower] = 4.0 * (xl**-12 - xl**-6)
        dphidx[lower] = 4.0 * (-12*xl**-13 + 6*xl**-7)
    if np.any(middle):
        xx = x[middle]
        a, b, c0, c2, c4, c6 = POTENTIAL_COEFF
        energy[middle] = a*xx**-12 - b*xx**-6 + c0 + c2*xx**2 + c4*xx**4 + c6*xx**6
        dphidx[middle] = -12*a*xx**-13 + 6*b*xx**-7 + 2*c2*xx + 4*c4*xx**3 + 6*c6*xx**5
    return energy, dphidx / sigma


def energy_forces(positions: np.ndarray, types: np.ndarray) -> tuple[float, np.ndarray]:
    tree = cKDTree(positions)
    pairs = tree.query_pairs(3.5, output_type="ndarray")
    forces = np.zeros_like(positions, dtype=float)
    if pairs.size == 0:
        return 0.0, forces
    i = pairs[:, 0]
    j = pairs[:, 1]
    delta = positions[j] - positions[i]
    r = np.linalg.norm(delta, axis=1)
    positive = r > 0.0
    i, j, delta, r = i[positive], j[positive], delta[positive], r[positive]
    sigma = pair_sigma(types[i], types[j])
    active = r < 2.5 * sigma
    i, j, delta, r, sigma = i[active], j[active], delta[active], r[active], sigma[active]
    if r.size == 0:
        return 0.0, forces
    energy, derivative = pair_energy_derivative(r, sigma)
    pair_force_on_i = derivative[:, None] * delta / r[:, None]
    np.add.at(forces, i, pair_force_on_i)
    np.add.at(forces, j, -pair_force_on_i)
    return float(np.sum(energy)), forces


def affine_positions(positions: np.ndarray, mode: str, gamma: float) -> np.ndarray:
    result = positions.copy()
    if mode == "xz":
        result[:, 0] += gamma * positions[:, 2]
    elif mode == "xy":
        result[:, 0] += gamma * positions[:, 1]
    else:
        raise ValueError(mode)
    return result


def reconstruct_xi(positions: np.ndarray, types: np.ndarray, mode: str, step: float = 2.0e-5) -> np.ndarray:
    _, f_plus = energy_forces(affine_positions(positions, mode, step), types)
    _, f_minus = energy_forces(affine_positions(positions, mode, -step), types)
    return -(f_plus - f_minus) / (2.0 * step)


def reconstruct_hq(positions: np.ndarray, types: np.ndarray, q: np.ndarray) -> np.ndarray:
    amplitude = float(np.max(np.abs(q))) if q.size else 0.0
    step = 2.0e-5 / max(1.0, amplitude)
    _, f_plus = energy_forces(positions + step*q, types)
    _, f_minus = energy_forces(positions - step*q, types)
    return -(f_plus - f_minus) / (2.0 * step)


def reconstruct_born(positions: np.ndarray, types: np.ndarray, mode: str, step: float = 2.0e-4) -> float:
    e0, _ = energy_forces(positions, types)
    ep, _ = energy_forces(affine_positions(positions, mode, step), types)
    em, _ = energy_forces(affine_positions(positions, mode, -step), types)
    return (ep - 2.0*e0 + em) / (step*step)


def ordering(values: list[float]) -> str:
    scale = max(1.0, *(abs(v) for v in values))
    tol = 1.0e-8 * scale
    differences = np.diff(np.asarray(values, dtype=float))
    positive = differences > tol
    negative = differences < -tol
    zero = ~(positive | negative)
    if bool(zero.all()):
        return "constant"
    if bool(positive.all()):
        return "strictly_increasing"
    if bool(negative.all()):
        return "strictly_decreasing"
    if bool((positive | zero).all()):
        return "nondecreasing"
    if bool((negative | zero).all()):
        return "nonincreasing"
    return "mixed"


def numeric_fraction(observed: float, reference: float, scale: float = 0.02, floor: float = 1.0e-8) -> tuple[float, dict[str, float]]:
    absolute_error = abs(observed - reference)
    relative_error = absolute_error / max(abs(reference), floor)
    if relative_error <= 1.0e-4:
        fraction = 1.0
    else:
        z = relative_error / scale
        fraction = 1.0 / (1.0 + z*z)
    return fraction, {
        "observed": observed,
        "reference": reference,
        "absolute_error": absolute_error,
        "relative_error": relative_error,
        "percentage_error": 100.0 * relative_error,
        "curve_scale": scale,
        "normalized_error": relative_error / scale,
    }


@dataclass
class CheckResult:
    check_id: str
    points: float
    earned: float
    code: str
    observed: Any
    expected: str
    next_check: str
    invalidated_by: list[str]

    @property
    def passed(self) -> bool:
        return math.isclose(self.earned, self.points, rel_tol=0.0, abs_tol=1.0e-9)

    def as_dict(self) -> dict[str, Any]:
        return {
            "check_id": self.check_id,
            "earned_points": self.earned,
            "max_points": self.points,
            "failure_code": self.code,
            "observed": self.observed,
            "expected_condition": self.expected,
            "next_check": self.next_check,
            "dependency_invalidations": self.invalidated_by,
        }


class Evaluator:
    def __init__(self, submission: Path, qa_mode: bool = False):
        self.submission = submission
        self.specs = QA_SPECS if qa_mode else PRODUCTION_SPECS
        self.results: dict[str, CheckResult] = {}
        self.manifest: dict[str, Any] | None = None
        self.relations: dict[str, Any] | None = None
        self.csv_rows: list[dict[str, str]] = []
        self.npz: Any = None
        self.states: dict[str, dict[str, np.ndarray]] = {}
        self.cache: dict[tuple[str, str, str], Any] = {}

    def record(self, check_id: str, points: float, earned: float, code: str, observed: Any, expected: str, next_check: str, dependencies: tuple[str, ...] = ()) -> None:
        invalid = [dep for dep in dependencies if dep not in self.results or not self.results[dep].passed]
        if invalid:
            self.results[check_id] = CheckResult(check_id, points, 0.0, "ARTIFACT_DEPENDENCY_INVALID", observed, expected, next_check, invalid)
        else:
            self.results[check_id] = CheckResult(check_id, points, earned, code, observed, expected, next_check, [])

    def load_bundle(self) -> tuple[bool, list[str]]:
        errors: list[str] = []
        paths = {name: self.submission / name for name in REQUIRED_FILES}
        missing = [name for name, path in paths.items() if not path.is_file()]
        if missing:
            return False, [f"missing:{name}" for name in missing]
        try:
            self.manifest = json.loads(paths["run_manifest.json"].read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"manifest_parse:{exc}")
        try:
            self.relations = json.loads(paths["relations.json"].read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"relations_parse:{exc}")
        try:
            with paths["shear_moduli.csv"].open(newline="", encoding="utf-8") as handle:
                reader = csv.DictReader(handle)
                if tuple(reader.fieldnames or ()) != CSV_COLUMNS:
                    errors.append("csv_columns")
                self.csv_rows = list(reader)
        except Exception as exc:
            errors.append(f"csv_parse:{exc}")
        try:
            self.npz = np.load(paths["response_states.npz"], allow_pickle=False)
            for key in self.npz.files:
                if self.npz[key].dtype.hasobject:
                    errors.append(f"npz_object:{key}")
        except Exception as exc:
            errors.append(f"npz_parse:{exc}")
        return not errors, errors

    def check_identity(self) -> None:
        ok, errors = self.load_bundle()
        if ok:
            assert self.manifest is not None and self.relations is not None and self.npz is not None
            manifest = self.manifest
            expected_top = {"schema_version", "run_id", "potential_id", "units", "conditions", "files"}
            if set(manifest) != expected_top:
                errors.append("manifest_keys")
            if manifest.get("schema_version") != "1.0" or manifest.get("potential_id") != "c2lj-xc2p5-v1":
                errors.append("manifest_schema_or_potential")
            run_id = manifest.get("run_id")
            if not isinstance(run_id, str) or not run_id:
                errors.append("run_id")
            if manifest.get("units") != EXPECTED_UNITS:
                errors.append("units")
            files = manifest.get("files")
            if not isinstance(files, dict) or set(files) != set(REQUIRED_FILES) - {"run_manifest.json"}:
                errors.append("file_ledger_keys")
            else:
                for name in files:
                    record = files[name]
                    if not isinstance(record, dict) or set(record) not in ({"sha256"}, {"sha256", "path"}) or record.get("path", name) != name or record.get("sha256") != sha256_file(self.submission / name):
                        errors.append(f"hash:{name}")
            conditions = manifest.get("conditions")
            expected_ids = [spec["id"] for spec in self.specs]
            if not isinstance(conditions, list) or [c.get("condition_id") for c in conditions if isinstance(c, dict)] != expected_ids:
                errors.append("condition_order")
            if len(self.csv_rows) != len(self.specs) or [row.get("condition_id") for row in self.csv_rows] != expected_ids:
                errors.append("csv_condition_order")
            try:
                if self.npz["schema_version"].shape != (1,) or str(self.npz["schema_version"][0]) != "1.0":
                    errors.append("npz_schema")
                if self.npz["run_id"].shape != (1,) or str(self.npz["run_id"][0]) != run_id:
                    errors.append("npz_run_id")
                if list(map(str, self.npz["condition_ids"].tolist())) != expected_ids:
                    errors.append("npz_condition_ids")
            except Exception as exc:
                errors.append(f"npz_identity:{exc}")
            if set(self.relations) != {"schema_version", "run_id", "relations"} or self.relations.get("schema_version") != "1.0" or self.relations.get("run_id") != run_id:
                errors.append("relations_identity")
            if isinstance(conditions, list) and len(conditions) == len(self.specs):
                for spec, condition, row in zip(self.specs, conditions, self.csv_rows):
                    if not isinstance(condition, dict):
                        errors.append(f"condition_record:{spec['id']}")
                        continue
                    required = {"condition_id", "state_id", "N", "Lx", "Ly", "Lz", "seed", "preparation_method"}
                    if set(condition) != required or not is_hex64(condition.get("state_id")) or not isinstance(condition.get("seed"), int) or not condition.get("preparation_method"):
                        errors.append(f"condition_fields:{spec['id']}")
                        continue
                    cid = spec["id"]
                    try:
                        sid = canonical_state_id(self.npz[f"{cid}__positions"], self.npz[f"{cid}__types"], self.npz[f"{cid}__box"])
                        if sid != condition["state_id"] or row.get("state_id") != sid:
                            errors.append(f"state_id:{cid}")
                    except Exception as exc:
                        errors.append(f"state_hash:{cid}:{exc}")
        self.record(
            "process.identity_lineage", 8.0, 8.0 if not errors else 0.0,
            "PASS" if not errors else "ARTIFACT_LINEAGE_INVALID",
            {"errors": errors}, "exact hashes, IDs, schemas, and joins", "inspect run_manifest.json and file hashes",
        )

    def check_state(self) -> None:
        errors: list[str] = []
        if self.npz is not None:
            expected_global = {"schema_version", "run_id", "condition_ids"}
            expected_keys = set(expected_global)
            suffixes = ("positions", "types", "box", "clamped_xz", "clamped_xy", "xi_xz", "xi_xy", "q_xz", "q_xy")
            for spec in self.specs:
                cid, n = spec["id"], spec["N"]
                expected_keys.update(f"{cid}__{suffix}" for suffix in suffixes)
                try:
                    state = {suffix: self.npz[f"{cid}__{suffix}"] for suffix in suffixes}
                    self.states[cid] = state
                    positions, types, box = state["positions"], state["types"], state["box"]
                    if positions.shape != (n, 3) or positions.dtype != np.float64 or not finite_array(positions):
                        errors.append(f"positions:{cid}")
                    if types.shape != (n,) or not np.issubdtype(types.dtype, np.signedinteger) or not np.isin(types, [1, 2]).all():
                        errors.append(f"types:{cid}")
                    else:
                        if int(np.sum(types == 1)) != spec["small"] or int(np.sum(types == 2)) != spec["large"]:
                            errors.append(f"composition:{cid}")
                    expected_box = np.array([[0.0, spec["dims"][0]], [0.0, spec["dims"][1]], [0.0, spec["dims"][2]]])
                    if box.shape != (3, 2) or box.dtype != np.float64 or not finite_array(box) or not np.array_equal(box, expected_box):
                        errors.append(f"box:{cid}")
                    elif np.any(positions < box[:, 0] - 1e-10) or np.any(positions > box[:, 1] + 1e-10):
                        errors.append(f"bounds:{cid}")
                    for mode in MODES:
                        mask = state[f"clamped_{mode}"]
                        xi = state[f"xi_{mode}"]
                        q = state[f"q_{mode}"]
                        if mask.shape != (n, 3) or mask.dtype != np.bool_:
                            errors.append(f"mask_shape:{cid}:{mode}")
                            continue
                        axis = 2 if mode == "xz" else 1
                        particle_mask = (positions[:, axis] <= box[axis, 0] + 1.0) | (positions[:, axis] >= box[axis, 1] - 1.0)
                        expected_mask = np.repeat(particle_mask[:, None], 3, axis=1)
                        if not np.array_equal(mask, expected_mask):
                            errors.append(f"mask_definition:{cid}:{mode}")
                        if xi.shape != (n, 3) or xi.dtype != np.float64 or not finite_array(xi):
                            errors.append(f"xi:{cid}:{mode}")
                        if q.shape != (n, 3) or q.dtype != np.float64 or not finite_array(q):
                            errors.append(f"q:{cid}:{mode}")
                        if xi.shape == (n, 3) and q.shape == (n, 3) and (np.any(xi[expected_mask] != 0.0) or np.any(q[expected_mask] != 0.0)):
                            errors.append(f"clamped_nonzero:{cid}:{mode}")
                    if positions.shape == (n, 3) and types.shape == (n,) and finite_array(positions):
                        tree = cKDTree(positions)
                        pairs = tree.query_pairs(0.77, output_type="ndarray")
                        if pairs.size:
                            delta = positions[pairs[:, 1]] - positions[pairs[:, 0]]
                            distances = np.linalg.norm(delta, axis=1)
                            sigma = pair_sigma(types[pairs[:, 0]], types[pairs[:, 1]])
                            if np.any(distances < 0.55*sigma):
                                errors.append(f"overlap:{cid}")
                except Exception as exc:
                    errors.append(f"state_parse:{cid}:{exc}")
            if set(self.npz.files) != expected_keys:
                errors.append("npz_key_set")
        else:
            errors.append("npz_unavailable")
        self.record(
            "process.state_realization", 12.0, 12.0 if not errors else 0.0,
            "PASS" if not errors else "STRUCTURE_REALIZATION_INVALID", {"errors": errors},
            "public boxes, counts, types, masks, finite arrays, and no severe overlaps", "inspect response_states.npz realization",
            ("process.identity_lineage",),
        )

    def check_equilibrium(self) -> None:
        components: list[dict[str, Any]] = []
        passed = 0
        total = len(self.specs) + len(self.specs)*len(MODES)
        for spec in self.specs:
            cid = spec["id"]
            if cid not in self.states:
                continue
            state = self.states[cid]
            _, forces = energy_forces(state["positions"], state["types"])
            rms = float(np.sqrt(np.mean(forces*forces)))
            force_ok = rms <= 1.0e-5
            passed += int(force_ok)
            components.append({"condition": cid, "force_rms": rms, "pass": force_ok})
            self.cache[(cid, "state", "forces")] = forces
            for mode in MODES:
                q = state[f"q_{mode}"]
                hq = reconstruct_hq(state["positions"], state["types"], q)
                self.cache[(cid, mode, "hq")] = hq
                qnorm = float(np.linalg.norm(q))
                curvature = float(np.sum(q*hq))
                slack = 1.0e-7 * max(1.0, qnorm*float(np.linalg.norm(hq)))
                stable = curvature >= -slack
                passed += int(stable)
                components.append({"condition": cid, "mode": mode, "qHq": curvature, "pass": stable})
        earned = 10.0 * passed / total if total else 0.0
        self.record(
            "process.equilibrium_stability", 10.0, earned,
            "PASS" if passed == total else "NUMERICS_EQUILIBRIUM_INVALID", components,
            "stationary forces and nonnegative reported directional curvature", "recheck minimization and response direction",
            ("process.state_realization",),
        )

    def check_response(self) -> None:
        components: list[dict[str, Any]] = []
        passed = 0
        total = len(self.specs)*len(MODES)*3
        for spec in self.specs:
            cid = spec["id"]
            if cid not in self.states:
                continue
            state = self.states[cid]
            for mode in MODES:
                mask = state[f"clamped_{mode}"]
                submitted_xi = state[f"xi_{mode}"]
                reconstructed_xi = reconstruct_xi(state["positions"], state["types"], mode)
                reconstructed_xi[mask] = 0.0
                hq = self.cache.get((cid, mode, "hq"))
                if hq is None:
                    hq = reconstruct_hq(state["positions"], state["types"], state[f"q_{mode}"])
                hq = np.asarray(hq).copy()
                hq[mask] = 0.0
                free = ~mask
                scale = max(1.0, float(np.linalg.norm(reconstructed_xi[free])))
                xi_error = float(np.linalg.norm((submitted_xi-reconstructed_xi)[free])) / scale
                solve_error = float(np.linalg.norm((hq-reconstructed_xi)[free])) / scale
                clamp_ok = bool(np.all(submitted_xi[mask] == 0.0) and np.all(state[f"q_{mode}"][mask] == 0.0))
                xi_ok = xi_error <= 5.0e-3
                solve_ok = solve_error <= 5.0e-3
                passed += int(xi_ok) + int(solve_ok) + int(clamp_ok)
                components.append({"condition": cid, "mode": mode, "xi_relative_residual": xi_error, "Hq_relative_residual": solve_error, "clamped_zero": clamp_ok, "pass": xi_ok and solve_ok and clamp_ok})
                self.cache[(cid, mode, "xi")] = reconstructed_xi
                self.cache[(cid, mode, "hq")] = hq
        earned = 10.0 * passed / total if total else 0.0
        self.record(
            "process.response_causality", 10.0, earned,
            "PASS" if passed == total else "PHYSICS_RESPONSE_RESIDUAL_INVALID", components,
            "submitted Xi matches affine-force differences and Hq=Xi on free components", "recheck derivative signs, clamps, and linear solve",
            ("process.state_realization", "process.equilibrium_stability"),
        )

    def csv_map(self) -> dict[str, dict[str, str]]:
        return {row.get("condition_id", ""): row for row in self.csv_rows}

    def check_born(self) -> None:
        rows = self.csv_map()
        details: list[dict[str, Any]] = []
        fractions: list[float] = []
        for spec in self.specs:
            cid = spec["id"]
            state = self.states.get(cid)
            row = rows.get(cid)
            if state is None or row is None:
                fractions.extend([0.0, 0.0])
                continue
            for mode in MODES:
                try:
                    reference = reconstruct_born(state["positions"], state["types"], mode)
                    observed = float(row[f"B_{mode}"])
                    fraction, diagnostic = numeric_fraction(observed, reference)
                    fractions.append(fraction)
                    details.append({"condition": cid, "mode": mode, **diagnostic})
                    self.cache[(cid, mode, "B")] = reference
                except Exception as exc:
                    fractions.append(0.0)
                    details.append({"condition": cid, "mode": mode, "error": str(exc)})
        earned = 10.0 * sum(fractions) / (len(self.specs)*len(MODES))
        self.record(
            "quantitative.born", 10.0, earned,
            "PASS" if math.isclose(earned, 10.0, abs_tol=1e-9) else "VALUE_BORN_MISMATCH", details,
            "continuous agreement with independent energy second differences", "compare B columns against the submitted state",
            ("process.state_realization", "process.equilibrium_stability"),
        )

    def check_correction(self) -> None:
        rows = self.csv_map()
        details: list[dict[str, Any]] = []
        fractions: list[float] = []
        for spec in self.specs:
            cid = spec["id"]
            state, row = self.states.get(cid), rows.get(cid)
            if state is None or row is None:
                fractions.extend([0.0, 0.0])
                continue
            for mode in MODES:
                try:
                    xi = self.cache[(cid, mode, "xi")]
                    reference = float(np.sum(xi * state[f"q_{mode}"]))
                    observed = float(row[f"C_{mode}"])
                    fraction, diagnostic = numeric_fraction(observed, reference)
                    fractions.append(fraction)
                    details.append({"condition": cid, "mode": mode, **diagnostic})
                    self.cache[(cid, mode, "C")] = reference
                except Exception as exc:
                    fractions.append(0.0)
                    details.append({"condition": cid, "mode": mode, "error": str(exc)})
        earned = 10.0 * sum(fractions) / (len(self.specs)*len(MODES))
        self.record(
            "quantitative.correction", 10.0, earned,
            "PASS" if math.isclose(earned, 10.0, abs_tol=1e-9) else "VALUE_CORRECTION_MISMATCH", details,
            "continuous agreement with independent Xi-dot-q", "compare C columns against reconstructed Xi and q",
            ("process.state_realization", "process.equilibrium_stability", "process.response_causality"),
        )

    def check_modulus(self) -> None:
        rows = self.csv_map()
        details: list[dict[str, Any]] = []
        fractions: list[float] = []
        for spec in self.specs:
            cid = spec["id"]
            state, row = self.states.get(cid), rows.get(cid)
            if state is None or row is None:
                fractions.extend([0.0, 0.0])
                continue
            volume = math.prod(spec["dims"])
            for mode in MODES:
                try:
                    born = self.cache.get((cid, mode, "B"))
                    if born is None:
                        born = reconstruct_born(state["positions"], state["types"], mode)
                        self.cache[(cid, mode, "B")] = born
                    correction = self.cache.get((cid, mode, "C"))
                    if correction is None:
                        xi = self.cache[(cid, mode, "xi")]
                        correction = float(np.sum(xi*state[f"q_{mode}"]))
                        self.cache[(cid, mode, "C")] = correction
                    reference = (float(born) - float(correction)) / volume
                    observed = float(row[f"mu_{mode}"])
                    fraction, diagnostic = numeric_fraction(observed, reference)
                    fractions.append(fraction)
                    details.append({"condition": cid, "mode": mode, **diagnostic})
                    self.cache[(cid, mode, "mu")] = reference
                except Exception as exc:
                    fractions.append(0.0)
                    details.append({"condition": cid, "mode": mode, "error": str(exc)})
        earned = 16.0 * sum(fractions) / (len(self.specs)*len(MODES))
        self.record(
            "quantitative.modulus", 16.0, earned,
            "PASS" if math.isclose(earned, 16.0, abs_tol=1e-9) else "VALUE_MODULUS_MISMATCH", details,
            "continuous agreement with independently reconstructed (B-C)/V", "compare mu columns against native-state reconstruction",
            ("process.state_realization", "process.equilibrium_stability", "process.response_causality"),
        )

    def relation_map(self) -> dict[str, dict[str, Any]]:
        if not isinstance(self.relations, dict) or not isinstance(self.relations.get("relations"), list):
            return {}
        items = self.relations["relations"]
        if [item.get("mode") for item in items if isinstance(item, dict)] != list(MODES):
            return {}
        return {item["mode"]: item for item in items if isinstance(item, dict)}

    def check_nonaffine_relation(self) -> None:
        records = self.relation_map()
        components: list[dict[str, Any]] = []
        passed = 0
        total = 4
        for mode in MODES:
            record = records.get(mode, {})
            corrections = [self.cache.get((spec["id"], mode, "C"), float("nan")) for spec in self.specs]
            born = [self.cache.get((spec["id"], mode, "B"), float("nan")) for spec in self.specs]
            moduli = [self.cache.get((spec["id"], mode, "mu"), float("nan")) for spec in self.specs]
            if any(not math.isfinite(float(v)) for v in corrections + born + moduli):
                components.append({"mode": mode, "error": "native_values_unavailable"})
                continue
            corr_ref = all(float(v) >= -1.0e-8*max(1.0, abs(float(v))) for v in corrections)
            born_ref = all(float(mu) <= float(b)/math.prod(spec["dims"]) + 1.0e-8*max(1.0, abs(float(b)/math.prod(spec["dims"]))) for mu, b, spec in zip(moduli, born, self.specs))
            corr_ok = isinstance(record.get("all_correction_nonnegative"), bool) and record.get("all_correction_nonnegative") == corr_ref and corr_ref
            born_ok = isinstance(record.get("all_mu_not_above_born"), bool) and record.get("all_mu_not_above_born") == born_ref and born_ref
            passed += int(corr_ok) + int(born_ok)
            components.append({"mode": mode, "correction_reference": corr_ref, "born_reference": born_ref, "reported_correction": record.get("all_correction_nonnegative"), "reported_born": record.get("all_mu_not_above_born")})
        earned = 8.0 * passed / total
        self.record(
            "relational.nonaffine", 8.0, earned,
            "PASS" if passed == total else "PHYSICS_NONAFFINE_RELATION_INVALID", components,
            "stable-state inequalities hold and both Boolean reports agree", "inspect correction sign, Hessian solve, and relation Booleans",
            ("process.equilibrium_stability", "process.response_causality"),
        )

    def validated_mu_rows(self, mode: str) -> list[tuple[float, float]]:
        result = []
        for spec in self.specs:
            ratio = spec["dims"][0] / spec["dims"][2]
            value = self.cache.get((spec["id"], mode, "mu"))
            if value is None or not math.isfinite(float(value)):
                return []
            result.append((ratio, float(value)))
        return sorted(result)

    def check_ordering(self) -> None:
        records = self.relation_map()
        components = []
        passed = 0
        allowed = {"strictly_increasing", "nondecreasing", "mixed", "nonincreasing", "strictly_decreasing", "constant"}
        for mode in MODES:
            record = records.get(mode, {})
            values = [value for _, value in self.validated_mu_rows(mode)]
            if len(values) != len(self.specs):
                components.append({"mode": mode, "error": "native_values_unavailable"})
                continue
            reference = ordering(values)
            observed = record.get("ordering_with_increasing_ratio")
            ok = observed in allowed and observed == reference
            passed += int(ok)
            components.append({"mode": mode, "observed": observed, "reference": reference, "values_ascending_ratio": values})
        earned = 8.0 * passed / len(MODES)
        self.record(
            "relational.ordering", 8.0, earned,
            "PASS" if passed == len(MODES) else "TREND_ORDERING_REPORT_INVALID", components,
            "reported enum equals the ordering of validated values; every enum branch is allowed", "recompute ordering after sorting ratios ascending",
            ("quantitative.modulus",),
        )

    def check_endpoints(self) -> None:
        records = self.relation_map()
        details = []
        fractions = []
        for mode in MODES:
            record = records.get(mode, {})
            pairs = self.validated_mu_rows(mode)
            if len(pairs) != len(self.specs):
                fractions.append(0.0)
                details.append({"mode": mode, "error": "native_values_unavailable"})
                continue
            low, high = pairs[0][1], pairs[-1][1]
            reference = (high-low) / abs(high) if high != 0.0 else float("nan")
            try:
                observed = float(record.get("endpoint_fractional_change"))
                absolute_error = abs(observed-reference)
                threshold = 1.0e-6 + 5.0e-3*abs(reference)
                if absolute_error <= threshold:
                    fraction = 1.0
                else:
                    z = absolute_error / threshold
                    fraction = 1.0 / (1.0 + z*z)
                fractions.append(fraction)
                details.append({"mode": mode, "observed": observed, "reference": reference, "absolute_error": absolute_error, "scale": threshold})
            except Exception as exc:
                fractions.append(0.0)
                details.append({"mode": mode, "error": str(exc)})
        earned = 8.0 * sum(fractions) / len(MODES)
        self.record(
            "relational.endpoints", 8.0, earned,
            "PASS" if math.isclose(earned, 8.0, abs_tol=1e-9) else "VALUE_ENDPOINT_RELATION_MISMATCH", details,
            "endpoint fractions match validated smallest/largest-ratio values for either sign", "recompute the public endpoint formula",
            ("quantitative.modulus",),
        )

    def evaluate(self) -> dict[str, Any]:
        self.check_identity()
        self.check_state()
        self.check_equilibrium()
        self.check_response()
        self.check_born()
        self.check_correction()
        self.check_modulus()
        self.check_nonaffine_relation()
        self.check_ordering()
        self.check_endpoints()
        ordered = [
            "process.identity_lineage", "process.state_realization", "process.equilibrium_stability", "process.response_causality",
            "quantitative.born", "quantitative.correction", "quantitative.modulus",
            "relational.nonaffine", "relational.ordering", "relational.endpoints",
        ]
        weighted_raw_points = sum(self.results[check_id].earned for check_id in ordered)
        return {
            "task_id": "31254.49.DELTASCIENCE.V1.CWQ.3",
            "weighted_raw_points": weighted_raw_points,
            "final_points": weighted_raw_points,
            "max_points": 100.0,
            "checks": [self.results[check_id].as_dict() for check_id in ordered],
            "dependency_invalidations": [
                {"check_id": check_id, "invalidated_by": self.results[check_id].invalidated_by}
                for check_id in ordered if self.results[check_id].invalidated_by
            ],
        }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("submission", nargs="?", default="/workspace/outputs")
    parser.add_argument("score_output", nargs="?", default=None)
    parser.add_argument("--qa-mode", action="store_true", help=argparse.SUPPRESS)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    qa_mode = bool(args.qa_mode or os.environ.get("CHECKER_QA_MODE") == "1")
    try:
        report = Evaluator(Path(args.submission), qa_mode=qa_mode).evaluate()
        rendered = json.dumps(report, indent=2, sort_keys=False, allow_nan=False)
    except Exception as exc:
        report = {
            "task_id": "31254.49.DELTASCIENCE.V1.CWQ.3",
            "weighted_raw_points": 0.0,
            "final_points": 0.0,
            "max_points": 100.0,
            "checks": [],
            "dependency_invalidations": [],
            "fatal_error": {"code": "INPUT_CHECKER_EVALUATION_FAILED", "detail": str(exc)},
        }
        rendered = json.dumps(report, indent=2)
    print(rendered)
    if args.score_output:
        Path(args.score_output).write_text(rendered + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
