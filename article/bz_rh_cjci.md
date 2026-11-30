# A Machine-Verified Conditional Theorem for the Riemann Hypothesis via the Base-Zero Operator Framework

**Author:** Ivan Silva | **ORCID:** 0009-0005-2284-8891
**Affiliation:** Carlonoscopen, LLC
**Journal:** CJCI | **Review status:** Self-assessed
**License:** CC BY 4.0

## Abstract

We present a conditional theorem relating the
Hilbert-Polya formulation of RH to Mathlib's
formal statement, machine-verified in Lean 4
and independently checked by nanoda. The theorem
BZ.vonNeumannRH proves Mathlib's RiemannHypothesis
under the hypothesis that every nontrivial zeta
zero satisfies rho = 1/2 + i*lambda. Uses only
propext, Quot.sound, Classical.choice. No sorryAx.

A public version was published September 15, 2025.
The BZ framework has been applied to 21 problems
including Navier-Stokes (formally verified, DOI
10.5281/zenodo.22689025) and RH.

## AI Assistance

BZ framework conceived by author. AI (OpenAI
GPT, local models, Claude for Lean) assisted
with implementation. Author takes full
responsibility.
