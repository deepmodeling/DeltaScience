> **DeltaScience continuous scoring (v1)**
> The final Harbor reward preserves the original continuous score, instead of applying the legacy 0/1 pass threshold. The original score is retained in `checker.stdout` at `final_points` (scale 0–100); reward = original score / 100. This replaces statements about the final binary reward below. Scientific calculations, submission requirements, integrity checks and original per-item scoring stay in force. Legacy pass/fail gates remain diagnostic. An incomplete evaluator result is not a measured zero. See `scoring.json`.

# Sample-specific non-affine shear response of amorphous cuboids

## Problem background

For an athermal amorphous solid under a scalar shear strain \(\gamma\), particles generally require non-affine displacements to remain in mechanical equilibrium. At an unstrained inherent configuration, define

\[
H_{ij}=\frac{\partial^2 U}{\partial r_i\partial r_j},\qquad
\Xi_i=\frac{\partial^2 U}{\partial r_i\partial\gamma},\qquad
B=\frac{\partial^2 U}{\partial\gamma^2}.
\]

For the free degrees of freedom, solve \(Hq=\Xi\), define \(C=\Xi^{\mathsf T}q\), and report

\[
\mu=\frac{B-C}{V}.
\]

Compute this response for free-standing binary-glass cuboids at three width-to-height ratios and for the \(xz\) and \(xy\) shear modes.

## Approach

Use reduced units with \(\sigma_{ss}=1\), \(\epsilon=1\), and particle mass \(m=1\). The pair length is \(\sigma_{ss}=1\), \(\sigma_{s\ell}=1.18\), or \(\sigma_{\ell\ell}=1.4\). For \(x=r/\sigma_{\alpha\beta}\), \(x_m=2^{1/6}\), and \(x_c=2.5\), use

\[
\phi_{\alpha\beta}(r)=\epsilon\begin{cases}
4(x^{-12}-x^{-6}), & x\le x_m,\\
a x^{-12}-b x^{-6}+c_0+c_2x^2+c_4x^4+c_6x^6, & x_m<x<x_c,\\
0, & x\ge x_c.
\end{cases}
\]

The six coefficients are the unique solution that makes the middle branch and its first two derivatives match the Lennard-Jones branch at \(x_m\), while the middle branch and its first two derivatives are zero at \(x_c\). This cutoff choice, equal pair-energy scale, composition, initial/nominal dimensions, particle counts, and clamp thickness below are benchmark completions.

Use these three conditions:

| `condition_id` | initial/nominal \(L_x\) | initial/nominal \(L_y\) | initial/nominal \(L_z\) | \(N\) | small | large |
|---|---:|---:|---:|---:|---:|---:|
| `ar_3p33` | 50 | 50 | 15 | 37500 | 18750 | 18750 |
| `ar_2p00` | 30 | 30 | 15 | 13500 | 6750 | 6750 |
| `ar_1p00` | 15 | 15 | 15 | 3376 | 1688 | 1688 |

For each condition, prepare a deterministic amorphous inherent configuration from the stated initial/nominal dimensions. Use non-periodic boundaries for the reported state. The melt/quench/minimization implementation, random seed, and analytic or converged numerical derivative implementation are solver-selectable and must be recorded in `run_manifest.json`.

For \(xz\), use \(x\mapsto x+\gamma z\) and clamp every Cartesian coordinate of particles whose unstrained \(z\) coordinate is within 1.0 of either \(z\)-face. For \(xy\), use \(x\mapsto x+\gamma y\) and clamp every Cartesian coordinate of particles whose unstrained \(y\) coordinate is within 1.0 of either \(y\)-face. Set the corresponding components of \(q\) and \(\Xi\) to zero and solve only over free components. Use \(V=L_xL_yL_z\). Do not impose periodic minimum-image interactions in the reported free-standing states.

## Reproduction target

For every condition and both shear modes, determine \(B\), \(C\), and \(\mu\) from the submitted inherent configuration. Also report the ordering of \(\mu\) with increasing \(L_x/L_z\), the endpoint fractional change, and whether the submitted values satisfy the stated Born/non-affine relations. All numerical results are sample-specific; no external paper value is an input or required target.

## Assets

There are no task-specific data assets. The declared environment contains LAMMPS and a Python numerical stack. A mathematically equivalent implementation is allowed.

## Workflow steps

1. Prepare one inherent binary-glass configuration for each listed condition using a recorded deterministic procedure.
2. Evaluate \(\Xi\), solve \(Hq=\Xi\) on the free coordinates, and evaluate \(B\) for both shear modes.
3. Compute the requested scalar values and cross-condition relations.
4. Serialize exactly the files and fields below.

## Output files

Write exactly these required artifacts under `/workspace/outputs`:

- `/workspace/outputs/run_manifest.json`
- `/workspace/outputs/response_states.npz`
- `/workspace/outputs/shear_moduli.csv`
- `/workspace/outputs/relations.json`

## Output contract

All floating-point arrays and numeric table fields must be finite. JSON text is UTF-8; CSV uses a header row and comma separators. `response_states.npz` must be a standard NumPy compressed archive without object arrays and must not exceed 512 MiB.

### `run_manifest.json`

Required top-level keys are `schema_version`, `run_id`, `potential_id`, `units`, `conditions`, and `files`. Use `schema_version="1.0"` and `potential_id="c2lj-xc2p5-v1"`. `run_id` is a nonempty string shared by all files. `units` is exactly:

```json
{"length":"sigma_ss","energy":"epsilon","modulus":"epsilon/sigma_ss^3"}
```

`conditions` is a three-element array in the table order above. Each object contains `condition_id` (string), `state_id` (64 lowercase hexadecimal characters), `N` (integer), `Lx`, `Ly`, `Lz` (reported configuration lengths), `seed` (integer), and `preparation_method` (nonempty string).

`files` has exactly the keys `response_states.npz`, `shear_moduli.csv`, and `relations.json`. Each value is an object containing `sha256`, holding the lowercase hexadecimal SHA-256 of that complete file. The original one-key object is valid. An optional `path` key may repeat the corresponding filename exactly; no other keys are allowed. This optional locator does not change any scientific requirement.

For each condition, compute `state_id` as SHA-256 over the byte concatenation, in this order, of its `positions` converted to little-endian float64 C order, `types` converted to signed int8 C order, and `box` converted to little-endian float64 C order.

### `response_states.npz`

The archive contains `schema_version` as a one-element Unicode array equal to `1.0`, `run_id` as a one-element Unicode array, and `condition_ids` as a Unicode array of shape `(3,)` in the listed order.

For every condition ID `<id>`, include these keys:

- `<id>__positions`: float64, shape `(N,3)`, coordinates in `sigma_ss`.
- `<id>__types`: signed integer, shape `(N,)`, values `1` (small) or `2` (large).
- `<id>__box`: float64, shape `(3,2)`, rows `[lower,upper]` for `x,y,z`, in `sigma_ss`.
- `<id>__clamped_xz` and `<id>__clamped_xy`: Boolean, shape `(N,3)`.
- `<id>__xi_xz` and `<id>__xi_xy`: float64, shape `(N,3)`, values of \(\Xi\) in `epsilon/sigma_ss`.
- `<id>__q_xz` and `<id>__q_xy`: float64, shape `(N,3)`, values of \(q\) in `sigma_ss` per unit strain.

Array rows use the same particle order within a condition. The box lower bounds are zero and its upper bounds are the reported configuration lengths \(L_x,L_y,L_z\). Required clamped components are zero in both `xi` and `q` arrays.

### `shear_moduli.csv`

Write exactly three rows in the listed condition order and exactly these columns:

```text
condition_id,state_id,N,Lx,Ly,Lz,ratio_Lx_Lz,B_xz,C_xz,mu_xz,B_xy,C_xy,mu_xy
```

Lengths are in `sigma_ss`; `ratio_Lx_Lz` is dimensionless; `B_*` and `C_*` are in `epsilon`; `mu_*` are in `epsilon/sigma_ss^3`. `state_id` joins the row to `run_manifest.json` and `response_states.npz`.

### `relations.json`

Required top-level keys are `schema_version`, `run_id`, and `relations`. Use `schema_version="1.0"`. `relations` is a two-element array ordered by mode `xz`, then `xy`. Each object contains:

- `mode`: `xz` or `xy`.
- `ordering_with_increasing_ratio`: one of `strictly_increasing`, `nondecreasing`, `mixed`, `nonincreasing`, `strictly_decreasing`, or `constant`, evaluated after sorting by `ratio_Lx_Lz` ascending.
- `endpoint_fractional_change`: \((\mu_{max\ ratio}-\mu_{min\ ratio})/|\mu_{max\ ratio}|\), dimensionless.
- `all_correction_nonnegative`: Boolean for all three rows in that mode.
- `all_mu_not_above_born`: Boolean for \(\mu\le B/V\) over all three rows in that mode.

## Self-check before finishing (optional, not scored)

Confirm that the four files exist, hashes and join identifiers agree, JSON/CSV/NPZ objects parse without object arrays, array shapes match the declared particle counts, and all required numeric values are finite.
