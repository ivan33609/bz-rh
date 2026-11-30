import Mathlib

open Complex

namespace BZ

noncomputable def alpha (p : ℕ) (hp : p.Prime) : ℝ :=
  1 / (1 + Real.log p)

lemma alpha_pos (p : ℕ) (hp : p.Prime) : 0 < alpha p hp := by
  have hp1 : 1 ≤ p := hp.one_le
  have hpreal : 1 ≤ (p : ℝ) := by exact_mod_cast hp1
  have hlog : 0 ≤ Real.log p := Real.log_nonneg hpreal
  unfold alpha
  positivity

lemma alpha_le_one (p : ℕ) (hp : p.Prime) : alpha p hp ≤ 1 := by
  have hp1 : 1 ≤ p := hp.one_le
  have hpreal : 1 ≤ (p : ℝ) := by exact_mod_cast hp1
  have hlog : 0 ≤ Real.log p := Real.log_nonneg hpreal
  have hden : 0 < 1 + Real.log p := by positivity
  unfold alpha
  field_simp
  linarith

noncomputable def sinc (t : ℝ) : ℝ :=
  if t = 0 then 1 else Real.sin t / t

noncomputable def gaussianKernel (x y : ℝ) : ℝ :=
  Real.exp (-(x - y)^2)

noncomputable def weight (σ : ℝ) (p : ℕ) (m : ℕ) : ℝ :=
  p ^ (-(σ * m))

structure WeightDecay (σ : ℝ) where
  sigma_gt_one : σ > 1
  C : ℝ
  C_pos : C > 0

noncomputable def exactTrace (p : ℕ) (hp : p.Prime) (m : ℕ) : ℂ :=
  Complex.exp (I * alpha p hp * m / 2) *
  Complex.ofReal (sinc (alpha p hp * m / 2))

end BZ
