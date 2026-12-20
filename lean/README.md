# Lean status

This folder contains a small, Mathlib-free Lean 4 project for the **finite**
part of the A403386 argument. It does not formalize the main analytic theorem.

## What is checked

In `lean/A403386/`:

- `A403386/Finite.lean` defines the two roll permutations and proves, by
  kernel reduction (`decide`, without `sorry` or `native_decide`), that:
  - they generate all of \(S_4\);
  - the two-step products generate \(A_4\);
  - the identity occurs with multiplicity \(4\);
  - all two-step products are even and lie in the explicit list of the
    twelve elements of \(A_4\).
- `A403386/Walks.lean` verifies
  \[
  a(0)=1,\quad a(1)=4,\quad a(2)=28,\quad a(3)=232,\quad a(4)=2108.
  \]
- `A403386/CheckAxioms.lean` prints the axiom dependencies.

The finite results use only Lean's standard axioms (`propext`,
`Classical.choice`, `Quot.sound`; the small walk check uses only `propext`).

## What is not checked

The analytic asymptotic theorem
\[
a(n)\sim\frac{1}{12}\binom{2n}{n}^{2}\sim\frac{16^n}{12\pi n}
\]
is **not** stated or proved in Lean here. Formalizing it would require
matrix-valued Fourier analysis on the two-torus, a spectral-gap argument at
the two critical angles, compactness/equality-case arguments, Stirling's
formula, and the final assembly. This repository makes no claim that the main
theorem is formally verified.

## Reproduce

With Lean 4.38.0-rc2 available (for example through `elan`):

```bash
cd lean/A403386
lake build
lake env lean A403386/CheckAxioms.lean
```

The expected axiom output is:

```text
'A403386.finite_group_facts' depends on axioms: [propext, Classical.choice, Quot.sound]
'A403386.countA_small' depends on axioms: [propext]
```

The `n = 4` walk computation takes roughly 40 seconds on a typical machine.
