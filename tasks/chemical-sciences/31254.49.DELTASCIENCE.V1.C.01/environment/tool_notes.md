# Tools available in this environment

Everything the task needs is installed; there is nothing to download.

- **RDKit** — `from rdkit import Chem`, `rdkit.Chem.QED`, `Crippen`,
  `Descriptors`, `FilterCatalog`, `AllChem`, and the `sascorer` module at
  `rdkit.Contrib.SA_Score.sascorer`.
- **Meeko** — the `mk_prepare_ligand.py` command converts an SDF into a PDBQT
  ligand file. The receptor in `inputs/` is already in PDBQT form, so you do not
  need `mk_prepare_receptor.py`.
- **AutoDock Vina 1.2.7** — the `vina` command is on `PATH`.

The reference molecule and every candidate are scored by the identical recipe:
embed a conformer from the SMILES (RDKit, `randomSeed 42`), MMFF-optimise,
convert to PDBQT with `mk_prepare_ligand.py`, then dock. See the task statement
for the box, seed and other Vina settings.

## Checking a submission

See /app/inputs/completion_rules.md for the full evaluation and publication procedure. A screening result alone cannot be submitted. READY denotes full acceptance and SCORED_PARTIAL denotes a completed evaluation below full acceptance.
