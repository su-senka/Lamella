# History

Lamella wasn't in version control while it was being written. Each commit is a copy that survived, dated by its files. The docs were written in December 2026 and describe the code of the commit they're in.

| Date | Version |
|---|---|
| Mar 2025 | `annealing/`, the first runner. Simulated annealing only, input paths in `const.py`. The rest of that version is lost. The day is unknown, the commit uses the 1st. |
| 27 Apr 2025 | The version attached to the master's thesis. Runs from `main.py` and a config file, places lamellae with a hard-core process, annealing is optional. |
| May 2025 | Lamella 2.2. No `main.py`, fewer placement attempts, different bound on the lamella width, more orientation samples, `utils/` added. The day is unknown, the commit uses the 1st. |
| 28 Jun 2026 | All random draws go through `core/rng.py`, so runs can be seeded and compared with [Tessa](https://github.com/su-senka/Tessa), the C# rewrite. |
| Jan 2027 | Three fixes from a comparison with the paper: the twinning threshold takes V_min and V_max over the inner grains, the width bound at the grain ends and the reachable-volume check use the growth rates, and all 101 values of the volume function are read. |

Not as in the original copies:

- `model/NiTi_pm3m.cif` came from ICSD and can't be redistributed. The file here is written by hand. The code only reads the symmetry operations from it, and the twinning output is byte-identical with both.
- The random number lines of 2.2 in `solver.py` and `sa.py` are reconstructed. They were overwritten in June 2026 without a backup, so they're taken from the thesis version.
- 2.2 is without its compiled Feret tools, old run output, unused orientation sets and a PDF with notes.

It isn't known if 2.2 is really newer than the thesis version, they're from the same weeks. The simulations for the thesis and the paper were run with another copy of 2.2, which hasn't been compared with this one.
