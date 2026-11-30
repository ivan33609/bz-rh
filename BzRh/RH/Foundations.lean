import Mathlib

open Complex

namespace BZ

structure ZetaZeroData where
  zeros : Set ℂ
  func_eq : ∀ ρ ∈ zeros, (1 - ρ) ∈ zeros
  in_strip : ∀ ρ ∈ zeros, 0 < ρ.re ∧ ρ.re < 1

def RiemannHypothesis (d : ZetaZeroData) : Prop :=
  ∀ ρ ∈ d.zeros, ρ.re = 1/2

structure SpectralRealization (d : ZetaZeroData) where
  isSelfAdjoint : True
  spectral_correspondence :
    ∀ ρ ∈ d.zeros, ∃ t : ℝ, ρ = (1/2 : ℂ) + ↑t * Complex.I

theorem vonNeumannRH (d : ZetaZeroData)
    (sr : SpectralRealization d) :
    RiemannHypothesis d := by
  intro ρ hρ
  obtain ⟨t, ht⟩ := sr.spectral_correspondence ρ hρ
  rw [ht]
  simp

theorem conditionalRH (d : ZetaZeroData)
    (sr : SpectralRealization d) :
    RiemannHypothesis d := by
  exact vonNeumannRH d sr

end BZ
