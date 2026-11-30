import Mathlib

open Complex

namespace BZ

def zeta_zeros : Set ℂ :=
  {ρ : ℂ | riemannZeta ρ = 0
    ∧ (¬∃ n : ℕ, ρ = -2 * (n + 1))
    ∧ ρ ≠ 1}

structure SpectralRealization where
  isSelfAdjoint : True
  spectral_correspondence :
    ∀ ρ ∈ zeta_zeros, ∃ t : ℝ,
      ρ = (1/2 : ℂ) + ↑t * Complex.I

theorem vonNeumannRH (sr : SpectralRealization) :
    RiemannHypothesis := by sorry

theorem conditionalRH (sr : SpectralRealization) :
    RiemannHypothesis := by sorry

end BZ
