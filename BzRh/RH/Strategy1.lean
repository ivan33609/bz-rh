import Mathlib
import BzRh.RH.Foundations

open Complex

namespace BZ

noncomputable def gaussianTest (Λ : ℝ) (u : ℝ) : ℝ :=
  Real.exp (-u^2 / (2 * Λ^2))

theorem gaussian_growth_off_critical
    (β γ : ℝ) (hβ : β ≠ 1/2) :
    ∃ c > 0, ∃ Λ₀ > 0, ∀ Λ ≥ Λ₀,
      Real.exp (-γ^2 / Λ^2) *
      Real.exp ((2*β - 1)^2 * Λ^2 / 4)
      ≥ Real.exp (c * Λ^2) := by
  have hne : 2*β - 1 ≠ 0 := by
    intro h
    apply hβ
    field_simp
    linarith
  have hsq : 0 < (2*β - 1)^2 := by
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · have hneg : 0 < -(2*β - 1) := neg_pos.mpr hlt
      have hpow := pow_pos hneg 2
      have heq : (-(2*β - 1))^2 = (2*β - 1)^2 := by ring
      linarith [hpow, heq]
    · exact pow_pos hgt 2
  set c := (2*β - 1)^2 / 8 with hc
  have hc_pos : 0 < c := div_pos hsq (by norm_num)
  refine ⟨c, hc_pos, 1, by norm_num, ?_⟩
  intro Λ hΛ
  sorry

theorem positivityGrowthRH (d : ZetaZeroData)
    (h_pos : True) (h_growth : True) :
    RiemannHypothesis d := by
  sorry

end BZ
