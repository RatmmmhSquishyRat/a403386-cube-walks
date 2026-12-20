# v1.0.0 — 2026-12-20

Initial public preprint release.

## Contents

- Compiled 7-page preprint PDF and LaTeX source.
- Chinese proof and status notes.
- Standard-library Python verification of the finite group model, the two-step operator, and the first terms.
- Pure Lean 4 project checking the finite permutation facts and initial terms.
- `CITATION.cff`, MIT license for code, and CC BY 4.0 for the manuscript.

## Status

This is an unrefereed preprint. It has not been submitted to arXiv or a journal and has not been peer reviewed. The analytic asymptotic theorem is not formalized in Lean; only the finite computations are machine-checked. The proof does not determine the sharp numerical decay rate mentioned in the OEIS entry.

## Verification

- `python3 proof/verify_A403386.py` — passes.
- `cd lean/A403386 && lake build` — passes with Lean 4.38.0-rc2.
- `lake env lean A403386/CheckAxioms.lean` — reports standard Lean axioms only.
