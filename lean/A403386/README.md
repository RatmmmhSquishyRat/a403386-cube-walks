# A403386 finite Lean project

This pure Lean 4 project checks the finite permutation facts and the first
values of the walk count used in the preprint. It uses no Mathlib.

It does **not** formalize the main analytic asymptotic theorem. See
[`../README.md`](../README.md) for the precise status.

```bash
lake build
lake env lean A403386/CheckAxioms.lean
```
