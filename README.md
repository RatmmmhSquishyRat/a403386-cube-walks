# Cube orientations on closed square-lattice walks

**A public, unrefereed preprint** proving the asymptotic conjecture in [OEIS A403386](https://oeis.org/A403386).

**Author:** Ratrat ([GitHub](https://github.com/RatmmmhSquishyRat))  
**Date:** 20 December 2026  
**Status:** unrefereed preprint; **not** a journal publication and **not** peer reviewed. The analytic proof of the main theorem is not formalized in Lean. Only the finite computations are machine-checked.

## Result

Let \(a(n)\) be the number of walks of length \(2n\) on the square lattice which roll a cube back to its starting square in its starting orientation. Then, as \(n\to\infty\),

\[
a(n) = \frac{1}{12}\binom{2n}{n}^{2} + O(\lambda^n)
\quad\text{for some }\lambda<16,
\]

and consequently

\[
a(n)\sim \frac{1}{12}\binom{2n}{n}^{2}
      \sim \frac{16^n}{12\pi n}.
\]

The proof uses the \(S_4\)-action on the four body diagonals of the cube, a Fourier decomposition of the two-step transition operator on \(A_4\), and a spectral gap at the two critical angles \((0,0)\) and \((\pi,\pi)\).

## Contents

- [paper/main.pdf](paper/main.pdf) — compiled preprint.
- [paper/main.tex](paper/main.tex) — LaTeX source.
- [docs/A403386-proof-zh.md](docs/A403386-proof-zh.md) — Chinese proof and status notes.
- [proof/verify_A403386.py](proof/verify_A403386.py) — standard-library Python verification of the finite group model, the two-step operator, and the first terms.
- [proof/expected-output.txt](proof/expected-output.txt) — output of that script.
- [lean/A403386](lean/A403386) — pure Lean 4 project checking the finite permutation facts and initial terms.
- [lean/README.md](lean/README.md) — what is and is not Lean-checked.

## Verification

The Python script uses only the standard library:

```bash
python3 proof/verify_A403386.py
```

It checks, among other things:

- \(r_N=(1\,3\,4\,2)\) and \(r_E=(1\,2\,3\,4)\) generate \(S_4\);
- the two-step support generates \(A_4\);
- \(\det(xI-L(A(0)))=x^3(x-4)^8(x-16)\);
- \(a(0),\ldots,a(5)=1,4,28,232,2108,20464\), agreeing with OEIS A403386.

The Lean project uses no Mathlib and no `sorry`. With Lean 4.38.0-rc2:

```bash
cd lean/A403386
lake build
lake env lean A403386/CheckAxioms.lean
```

The finite group facts depend only on Lean's standard axioms; the analytic asymptotic theorem is **not** formalized.

## What is not claimed

- This is **not** a peer-reviewed journal article.
- The main analytic theorem has **not** been independently verified in a proof assistant.
- The proof gives a qualitative exponential decay rate; it does **not** identify the sharp numerical rate suggested by the OEIS comment.
- No arXiv identifier or journal DOI is claimed.

The OEIS entry still labels the asymptotic statement as a conjecture as of 20 December 2026. This repository is an attempt to make the argument and its verification materials publicly available for scrutiny and discussion.

## Provenance and AI assistance

The proof, code, and finite Lean formalization were prepared in an autonomous research session using **DeepSeek Harness**, an AI agent, at the direction of the repository owner. The human author is the repository owner and takes responsibility for the content. AI systems are not listed as authors. The distinction between what is and is not machine-checked is stated above deliberately.

## License

- **Code** (Python scripts and Lean files): MIT License, see [LICENSE](LICENSE).
- **Manuscript and proof text** (`paper/`, `docs/`): Creative Commons Attribution 4.0 International, see [paper/LICENSE](paper/LICENSE).

## Citation

Until a DOI or journal reference is available, please cite the repository:

> Ratrat. (2026). *Equidistribution of cube orientations along closed square-lattice walks* (Version 1.0.0) [Preprint]. GitHub. https://github.com/RatmmmhSquishyRat/a403386-cube-walks

See also [CITATION.cff](CITATION.cff).

## Feedback

Corrections and comments are welcome through GitHub issues. Please do not treat this repository as a substitute for independent mathematical review.
