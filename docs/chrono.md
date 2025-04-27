# History

Lamella wasn't in version control while it was being written. Each commit is a copy that survived, dated by its files. The docs were written in December 2026 and describe the code of the commit they're in.

| Date | Version |
|---|---|
| Mar 2025 | `annealing/`, the first runner. Simulated annealing only, input paths in `const.py`. The rest of that version is lost. The day is unknown, the commit uses the 1st. |
| 27 Apr 2025 | The version attached to the master's thesis. Runs from `main.py` and a config file, places lamellae with a hard-core process, annealing is optional. |

Not as in the original copies:

- `model/NiTi_pm3m.cif` came from ICSD and can't be redistributed. The file here is written by hand. The code only reads the symmetry operations from it, and the twinning output is byte-identical with both.
