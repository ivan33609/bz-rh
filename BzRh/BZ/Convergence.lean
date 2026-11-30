import Mathlib

namespace BZ

noncomputable def primeTailBound (σ : ℝ) (Pmax : ℕ) : ℝ :=
  (1 / (1 - (2 : ℝ) ^ (-σ))) * ((Pmax : ℝ) ^ (1 - σ) / (σ - 1))

noncomputable def exponentTailBound (σ : ℝ) (Pmax Mmax : ℕ) : ℝ :=
  ((Pmax : ℝ) ^ (1 - σ) / (1 - (Pmax : ℝ) ^ (-σ))) *
  (Pmax : ℝ) ^ (-σ * (Mmax + 1))

end BZ
