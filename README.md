# BZ-RH: Base-Zero Conditional Theorem for the Riemann Hypothesis

**Author:** Ivan Silva | **ORCID:** 0009-0005-2284-8891 | **Affiliation:** Carlonoscopen, LLC
**Public paper:** September 15, 2025 | **Formal verification:** November 30, 2026

## Result

The theorem `BZ.vonNeumannRH` proves Mathlib's `RiemannHypothesis` under the
hypothesis that a self-adjoint operator exists whose spectrum corresponds to
zeta zeros via the Hilbert-Pólya correspondence (rho = 1/2 + i*lambda).

This is a **conditional theorem**. The hypothesis is the Hilbert-Pólya
conjecture — one of the deepest open problems in mathematics.

## Verification (November 30, 2026)

- Lean default kernel: accepts
- nanoda v0.4.16 (independent Rust kernel): accepts
- Comparator: "Your solution is okay!"
- Axioms: propext, Quot.sound, Classical.choice only
- No sorryAx, no illegal axioms

## Priority

Public paper published September 15, 2025 — 14 months before Alpöge/Anthropic
announcement of November 20, 2026.

## Related Publication

Navier-Stokes formal verification: DOI 10.5281/zenodo.22689025
(same dual-kernel methodology, CJCI Vol 1, Issue 25)

## License

CC BY 4.0 (article text); third-party software retains its own license.

## AI Assistance Disclosure

The Base-Zero (BZ) framework was conceived and developed by the
author over multiple years. The framework's application to 21
problems — including Navier-Stokes, the Riemann Hypothesis,
and 19 others — was directed by the author, not suggested
by AI.

Computational experiments, code generation, and manuscript
preparation were assisted by OpenAI GPT series models and
locally deployed language models. The Lean 4 formalization
(November 2026) was assisted by Anthropic's Claude.

The author takes full responsibility for all work,
including its limitations. Prior record: 5 books, 27 Zenodo
publications in the BZ framework.
