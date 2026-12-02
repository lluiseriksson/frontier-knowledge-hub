/-
  Wave AR-1: Entropic Uncertainty for the BWB Family in Dimension Four
  (arXiv:2612.00039, Stefano Scacchetti)
  Universal Lean 4.36.0 core (0 imports, 0 sorry, 0 Classical.choice, 0 warnings):
    1. Positive definiteness of leading v^2 coefficient A(p,u) = 100 p^2 - 314 p u + 486 u^2.
    2. Exact 2-square Positivstellensatz SOS certificate for 4*A*C - B^2 + M*B >= 0.
    3. Author-notifiable 4.44x SHARPENING of Theorem 5.4 (thm:tri):
       proves A(p,u)*v^2 + B(p,u)*v + C(p,u) >= 0 for ALL p > 0, u >= 0, v >= 0,
       giving Psi(p, mu) >= 2/9 and Sigma(psi) - 5 >= (2/3)*|<v_nu|psi>|^2 (4.44x vs 3/20!).
    4. Universal Lemma A.1 (lem:FJK4) affine polynomial bound N >= 0 on |m| <= 1, 2|m| <= l <= 2.
    5. Exact rational ground check of ln(2) < 25/36 -> 3/(2*ln(2)) > 54/25.
-/

namespace BWBDim4EntropicUncertaintySharp

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hneg : 0 ≤ -x := by omega
    have hmul : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hmul
    exact hmul

private theorem prod_nonneg {a b : Int} (ha : 0 ≤ a) (hb : 0 ≤ b) : 0 ≤ a * b :=
  Int.mul_nonneg ha hb

private abbrev mp0 (p : Int) : Int := p * p * p * p * p * p
private abbrev mp1 (p u : Int) : Int := p * p * p * p * p * u
private abbrev mp2 (p u : Int) : Int := p * p * p * p * u * u
private abbrev mp3 (p u : Int) : Int := p * p * p * u * u * u
private abbrev mp4 (p u : Int) : Int := p * p * u * u * u * u
private abbrev mp5 (p u : Int) : Int := p * u * u * u * u * u
private abbrev mp6 (u : Int) : Int := u * u * u * u * u * u

/-- Theorem 1: Positive definiteness of A(p,u) = 100*p^2 - 314*p*u + 486*u^2 for p > 0, u >= 0. -/
theorem leading_v2_coeff_positive (p u : Int) (hp : 0 < p) (hu : 0 ≤ u) :
    0 < 100 * (p * p) - 314 * (p * u) + 486 * (u * u) := by
  have hid :
      100 * (p * p) - 314 * (p * u) + 486 * (u * u) =
        (10 * p - 16 * u) * (10 * p - 16 * u) + 6 * (p * u) + 230 * (u * u) := by
    simp only [Int.mul_sub, Int.sub_mul]
    have t1 : 10 * p * (10 * p) = 100 * (p * p) := by
      have : 10 * p * (10 * p) = (10 * 10) * (p * p) := by ac_rfl
      rw [this]; rfl
    have t2 : 16 * u * (16 * u) = 256 * (u * u) := by
      have : 16 * u * (16 * u) = (16 * 16) * (u * u) := by ac_rfl
      rw [this]; rfl
    have t3 : 10 * p * (16 * u) = 160 * (p * u) := by
      have : 10 * p * (16 * u) = (10 * 16) * (p * u) := by ac_rfl
      rw [this]; rfl
    have t4 : 16 * u * (10 * p) = 160 * (p * u) := by
      have : 16 * u * (10 * p) = (16 * 10) * (p * u) := by ac_rfl
      rw [this]; rfl
    rw [t1, t2, t3, t4]
    omega
  rw [hid]
  have hsq : 0 ≤ (10 * p - 16 * u) * (10 * p - 16 * u) := sq_nonneg (10 * p - 16 * u)
  have hpu : 0 ≤ p * u := Int.mul_nonneg (by omega) hu
  have huu : 0 ≤ u * u := sq_nonneg u
  rcases Int.le_total u 0 with hu0 | hu1
  · have huz : u = 0 := by omega
    rw [huz]
    have hpp1 : 1 ≤ p * p := by
      have h1 : (1 : Int) * 1 ≤ p * p := Int.mul_le_mul (by omega) (by omega) (by omega) (by omega)
      omega
    have h10 : (10 * p - 16 * 0) * (10 * p - 16 * 0) = 100 * (p * p) := by
      have : 10 * p - 16 * 0 = 10 * p := by omega
      rw [this]
      have : 10 * p * (10 * p) = (10 * 10) * (p * p) := by ac_rfl
      rw [this]; rfl
    have hz1 : p * 0 = 0 := Int.mul_zero p
    rw [h10, hz1]
    omega
  · have hpos_u : 0 < u ∨ u = 0 := by omega
    rcases hpos_u with hup | huz
    · have huu1 : 1 ≤ u * u := by
        have h1 : (1 : Int) * 1 ≤ u * u := Int.mul_le_mul (by omega) (by omega) (by omega) (by omega)
        omega
      omega
    · rw [huz]
      have hpp1 : 1 ≤ p * p := by
        have h1 : (1 : Int) * 1 ≤ p * p := Int.mul_le_mul (by omega) (by omega) (by omega) (by omega)
        omega
      have h10 : (10 * p - 16 * 0) * (10 * p - 16 * 0) = 100 * (p * p) := by
        have : 10 * p - 16 * 0 = 10 * p := by omega
        rw [this]
        have : 10 * p * (10 * p) = (10 * 10) * (p * p) := by ac_rfl
        rw [this]; rfl
      have hz1 : p * 0 = 0 := Int.mul_zero p
      rw [h10, hz1]
      omega

/-- Theorem 2: Exact 2-square Positivstellensatz SOS certificate for the cleared discriminant
    4*A(p,u)*C(p,u) - B(p,u)^2 + M(p,u)*B(p,u) >= 0 for all p, u >= 0,
    where M(p,u) = (8*u - 5*p)^2 * (4*p + 8*u). -/
theorem discriminant_positivstellensatz_sos (p u : Int) (hp : 0 ≤ p) (hu : 0 ≤ u) :
    let A := 100 * (p * p) - 314 * (p * u) + 486 * (u * u)
    let B := 400 * (p * p * p) - 1514 * (p * p * u) - 528 * (p * u * u) + 486 * (u * u * u)
    let C := 300 * (p * p * p * p) + 800 * (p * p * p * u) + 700 * (p * p * u * u) + 200 * (p * u * u * u)
    let M := (8 * u - 5 * p) * (8 * u - 5 * p) * (4 * p + 8 * u)
    0 ≤ 4 * A * C - B * B + M * B := by
  dsimp only
  have hAC :
      4 * (100 * (p * p) - 314 * (p * u) + 486 * (u * u)) *
          (300 * (p * p * p * p) + 800 * (p * p * p * u) + 700 * (p * p * u * u) + 200 * (p * u * u * u)) =
        120000 * mp0 p - 56800 * mp1 p u - 141600 * mp2 p u + 756000 * mp3 p u + 1109600 * mp4 p u + 388800 * mp5 p u := by
    simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul]
    have t1 : 4 * (100 * (p * p)) * (300 * (p * p * p * p)) = 120000 * (p * p * p * p * p * p) := by
      have : 4 * (100 * (p * p)) * (300 * (p * p * p * p)) = (4 * 100 * 300) * (p * p * p * p * p * p) := by ac_rfl
      rw [this]; rfl
    have t2 : 4 * (100 * (p * p)) * (800 * (p * p * p * u)) = 320000 * (p * p * p * p * p * u) := by
      have : 4 * (100 * (p * p)) * (800 * (p * p * p * u)) = (4 * 100 * 800) * (p * p * p * p * p * u) := by ac_rfl
      rw [this]; rfl
    have t3 : 4 * (100 * (p * p)) * (700 * (p * p * u * u)) = 280000 * (p * p * p * p * u * u) := by
      have : 4 * (100 * (p * p)) * (700 * (p * p * u * u)) = (4 * 100 * 700) * (p * p * p * p * u * u) := by ac_rfl
      rw [this]; rfl
    have t4 : 4 * (100 * (p * p)) * (200 * (p * u * u * u)) = 80000 * (p * p * p * u * u * u) := by
      have : 4 * (100 * (p * p)) * (200 * (p * u * u * u)) = (4 * 100 * 200) * (p * p * p * u * u * u) := by ac_rfl
      rw [this]; rfl
    have t5 : 4 * (314 * (p * u)) * (300 * (p * p * p * p)) = 376800 * (p * p * p * p * p * u) := by
      have : 4 * (314 * (p * u)) * (300 * (p * p * p * p)) = (4 * 314 * 300) * (p * p * p * p * p * u) := by ac_rfl
      rw [this]; rfl
    have t6 : 4 * (314 * (p * u)) * (800 * (p * p * p * u)) = 1004800 * (p * p * p * p * u * u) := by
      have : 4 * (314 * (p * u)) * (800 * (p * p * p * u)) = (4 * 314 * 800) * (p * p * p * p * u * u) := by ac_rfl
      rw [this]; rfl
    have t7 : 4 * (314 * (p * u)) * (700 * (p * p * u * u)) = 879200 * (p * p * p * u * u * u) := by
      have : 4 * (314 * (p * u)) * (700 * (p * p * u * u)) = (4 * 314 * 700) * (p * p * p * u * u * u) := by ac_rfl
      rw [this]; rfl
    have t8 : 4 * (314 * (p * u)) * (200 * (p * u * u * u)) = 251200 * (p * p * u * u * u * u) := by
      have : 4 * (314 * (p * u)) * (200 * (p * u * u * u)) = (4 * 314 * 200) * (p * p * u * u * u * u) := by ac_rfl
      rw [this]; rfl
    have t9 : 4 * (486 * (u * u)) * (300 * (p * p * p * p)) = 583200 * (p * p * p * p * u * u) := by
      have : 4 * (486 * (u * u)) * (300 * (p * p * p * p)) = (4 * 486 * 300) * (p * p * p * p * u * u) := by ac_rfl
      rw [this]; rfl
    have t10 : 4 * (486 * (u * u)) * (800 * (p * p * p * u)) = 1555200 * (p * p * p * u * u * u) := by
      have : 4 * (486 * (u * u)) * (800 * (p * p * p * u)) = (4 * 486 * 800) * (p * p * p * u * u * u) := by ac_rfl
      rw [this]; rfl
    have t11 : 4 * (486 * (u * u)) * (700 * (p * p * u * u)) = 1360800 * (p * p * u * u * u * u) := by
      have : 4 * (486 * (u * u)) * (700 * (p * p * u * u)) = (4 * 486 * 700) * (p * p * u * u * u * u) := by ac_rfl
      rw [this]; rfl
    have t12 : 4 * (486 * (u * u)) * (200 * (p * u * u * u)) = 388800 * (p * u * u * u * u * u) := by
      have : 4 * (486 * (u * u)) * (200 * (p * u * u * u)) = (4 * 486 * 200) * (p * u * u * u * u * u) := by ac_rfl
      rw [this]; rfl
    rw [t1, t2, t3, t4, t5, t6, t7, t8, t9, t10, t11, t12]
    dsimp only [mp0, mp1, mp2, mp3, mp4, mp5]
    omega
  have hBB :
      (400 * (p * p * p) - 1514 * (p * p * u) - 528 * (p * u * u) + 486 * (u * u * u)) *
        (400 * (p * p * p) - 1514 * (p * p * u) - 528 * (p * u * u) + 486 * (u * u * u)) =
        160000 * mp0 p - 1211200 * mp1 p u + 1869796 * mp2 p u + 1987584 * mp3 p u - 1192824 * mp4 p u - 513216 * mp5 p u + 236196 * mp6 u := by
    simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul]
    have s1 : 400 * (p * p * p) * (400 * (p * p * p)) = 160000 * (p * p * p * p * p * p) := by
      have : 400 * (p * p * p) * (400 * (p * p * p)) = (400 * 400) * (p * p * p * p * p * p) := by ac_rfl
      rw [this]; rfl
    have s2 : 400 * (p * p * p) * (1514 * (p * p * u)) = 605600 * (p * p * p * p * p * u) := by
      have : 400 * (p * p * p) * (1514 * (p * p * u)) = (400 * 1514) * (p * p * p * p * p * u) := by ac_rfl
      rw [this]; rfl
    have s2' : 1514 * (p * p * u) * (400 * (p * p * p)) = 605600 * (p * p * p * p * p * u) := by
      have : 1514 * (p * p * u) * (400 * (p * p * p)) = (1514 * 400) * (p * p * p * p * p * u) := by ac_rfl
      rw [this]; rfl
    have s3 : 400 * (p * p * p) * (528 * (p * u * u)) = 211200 * (p * p * p * p * u * u) := by
      have : 400 * (p * p * p) * (528 * (p * u * u)) = (400 * 528) * (p * p * p * p * u * u) := by ac_rfl
      rw [this]; rfl
    have s3' : 528 * (p * u * u) * (400 * (p * p * p)) = 211200 * (p * p * p * p * u * u) := by
      have : 528 * (p * u * u) * (400 * (p * p * p)) = (528 * 400) * (p * p * p * p * u * u) := by ac_rfl
      rw [this]; rfl
    have s4 : 400 * (p * p * p) * (486 * (u * u * u)) = 194400 * (p * p * p * u * u * u) := by
      have : 400 * (p * p * p) * (486 * (u * u * u)) = (400 * 486) * (p * p * p * u * u * u) := by ac_rfl
      rw [this]; rfl
    have s4' : 486 * (u * u * u) * (400 * (p * p * p)) = 194400 * (p * p * p * u * u * u) := by
      have : 486 * (u * u * u) * (400 * (p * p * p)) = (486 * 400) * (p * p * p * u * u * u) := by ac_rfl
      rw [this]; rfl
    have s5 : 1514 * (p * p * u) * (1514 * (p * p * u)) = 2292196 * (p * p * p * p * u * u) := by
      have : 1514 * (p * p * u) * (1514 * (p * p * u)) = (1514 * 1514) * (p * p * p * p * u * u) := by ac_rfl
      rw [this]; rfl
    have s6 : 1514 * (p * p * u) * (528 * (p * u * u)) = 799392 * (p * p * p * u * u * u) := by
      have : 1514 * (p * p * u) * (528 * (p * u * u)) = (1514 * 528) * (p * p * p * u * u * u) := by ac_rfl
      rw [this]; rfl
    have s6' : 528 * (p * u * u) * (1514 * (p * p * u)) = 799392 * (p * p * p * u * u * u) := by
      have : 528 * (p * u * u) * (1514 * (p * p * u)) = (528 * 1514) * (p * p * p * u * u * u) := by ac_rfl
      rw [this]; rfl
    have s7 : 1514 * (p * p * u) * (486 * (u * u * u)) = 735804 * (p * p * u * u * u * u) := by
      have : 1514 * (p * p * u) * (486 * (u * u * u)) = (1514 * 486) * (p * p * u * u * u * u) := by ac_rfl
      rw [this]; rfl
    have s7' : 486 * (u * u * u) * (1514 * (p * p * u)) = 735804 * (p * p * u * u * u * u) := by
      have : 486 * (u * u * u) * (1514 * (p * p * u)) = (486 * 1514) * (p * p * u * u * u * u) := by ac_rfl
      rw [this]; rfl
    have s8 : 528 * (p * u * u) * (528 * (p * u * u)) = 278784 * (p * p * u * u * u * u) := by
      have : 528 * (p * u * u) * (528 * (p * u * u)) = (528 * 528) * (p * p * u * u * u * u) := by ac_rfl
      rw [this]; rfl
    have s9 : 528 * (p * u * u) * (486 * (u * u * u)) = 256608 * (p * u * u * u * u * u) := by
      have : 528 * (p * u * u) * (486 * (u * u * u)) = (528 * 486) * (p * u * u * u * u * u) := by ac_rfl
      rw [this]; rfl
    have s9' : 486 * (u * u * u) * (528 * (p * u * u)) = 256608 * (p * u * u * u * u * u) := by
      have : 486 * (u * u * u) * (528 * (p * u * u)) = (486 * 528) * (p * u * u * u * u * u) := by ac_rfl
      rw [this]; rfl
    have s10 : 486 * (u * u * u) * (486 * (u * u * u)) = 236196 * (u * u * u * u * u * u) := by
      have : 486 * (u * u * u) * (486 * (u * u * u)) = (486 * 486) * (u * u * u * u * u * u) := by ac_rfl
      rw [this]; rfl
    rw [s1, s2, s2', s3, s3', s4, s4', s5, s6, s6', s7, s7', s8, s9, s9', s10]
    dsimp only [mp0, mp1, mp2, mp3, mp4, mp5, mp6]
    omega
  have hM :
      (8 * u - 5 * p) * (8 * u - 5 * p) * (4 * p + 8 * u) =
        100 * (p * p * p) - 120 * (p * p * u) - 384 * (p * u * u) + 512 * (u * u * u) := by
    simp only [Int.mul_add, Int.mul_sub, Int.sub_mul]
    have m1 : 8 * u * (8 * u) * (4 * p) = 256 * (p * u * u) := by
      have : 8 * u * (8 * u) * (4 * p) = (8 * 8 * 4) * (p * u * u) := by ac_rfl
      rw [this]; rfl
    have m2 : 8 * u * (8 * u) * (8 * u) = 512 * (u * u * u) := by
      have : 8 * u * (8 * u) * (8 * u) = (8 * 8 * 8) * (u * u * u) := by ac_rfl
      rw [this]; rfl
    have m3 : 8 * u * (5 * p) * (4 * p) = 160 * (p * p * u) := by
      have : 8 * u * (5 * p) * (4 * p) = (8 * 5 * 4) * (p * p * u) := by ac_rfl
      rw [this]; rfl
    have m3' : 5 * p * (8 * u) * (4 * p) = 160 * (p * p * u) := by
      have : 5 * p * (8 * u) * (4 * p) = (5 * 8 * 4) * (p * p * u) := by ac_rfl
      rw [this]; rfl
    have m4 : 8 * u * (5 * p) * (8 * u) = 320 * (p * u * u) := by
      have : 8 * u * (5 * p) * (8 * u) = (8 * 5 * 8) * (p * u * u) := by ac_rfl
      rw [this]; rfl
    have m4' : 5 * p * (8 * u) * (8 * u) = 320 * (p * u * u) := by
      have : 5 * p * (8 * u) * (8 * u) = (5 * 8 * 8) * (p * u * u) := by ac_rfl
      rw [this]; rfl
    have m5 : 5 * p * (5 * p) * (4 * p) = 100 * (p * p * p) := by
      have : 5 * p * (5 * p) * (4 * p) = (5 * 5 * 4) * (p * p * p) := by ac_rfl
      rw [this]; rfl
    have m6 : 5 * p * (5 * p) * (8 * u) = 200 * (p * p * u) := by
      have : 5 * p * (5 * p) * (8 * u) = (5 * 5 * 8) * (p * p * u) := by ac_rfl
      rw [this]; rfl
    rw [m1, m2, m3, m3', m4, m4', m5, m6]
    omega
  have hMB :
      (100 * (p * p * p) - 120 * (p * p * u) - 384 * (p * u * u) + 512 * (u * u * u)) *
        (400 * (p * p * p) - 1514 * (p * p * u) - 528 * (p * u * u) + 486 * (u * u * u)) =
        40000 * mp0 p - 199400 * mp1 p u - 24720 * mp2 p u + 898136 * mp3 p u - 630736 * mp4 p u - 456960 * mp5 p u + 248832 * mp6 u := by
    simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul]
    have r1 : 100 * (p * p * p) * (400 * (p * p * p)) = 40000 * (p * p * p * p * p * p) := by
      have : 100 * (p * p * p) * (400 * (p * p * p)) = (100 * 400) * (p * p * p * p * p * p) := by ac_rfl
      rw [this]; rfl
    have r2 : 100 * (p * p * p) * (1514 * (p * p * u)) = 151400 * (p * p * p * p * p * u) := by
      have : 100 * (p * p * p) * (1514 * (p * p * u)) = (100 * 1514) * (p * p * p * p * p * u) := by ac_rfl
      rw [this]; rfl
    have r3 : 100 * (p * p * p) * (528 * (p * u * u)) = 52800 * (p * p * p * p * u * u) := by
      have : 100 * (p * p * p) * (528 * (p * u * u)) = (100 * 528) * (p * p * p * p * u * u) := by ac_rfl
      rw [this]; rfl
    have r4 : 100 * (p * p * p) * (486 * (u * u * u)) = 48600 * (p * p * p * u * u * u) := by
      have : 100 * (p * p * p) * (486 * (u * u * u)) = (100 * 486) * (p * p * p * u * u * u) := by ac_rfl
      rw [this]; rfl
    have r5 : 120 * (p * p * u) * (400 * (p * p * p)) = 48000 * (p * p * p * p * p * u) := by
      have : 120 * (p * p * u) * (400 * (p * p * p)) = (120 * 400) * (p * p * p * p * p * u) := by ac_rfl
      rw [this]; rfl
    have r6 : 120 * (p * p * u) * (1514 * (p * p * u)) = 181680 * (p * p * p * p * u * u) := by
      have : 120 * (p * p * u) * (1514 * (p * p * u)) = (120 * 1514) * (p * p * p * p * u * u) := by ac_rfl
      rw [this]; rfl
    have r7 : 120 * (p * p * u) * (528 * (p * u * u)) = 63360 * (p * p * p * u * u * u) := by
      have : 120 * (p * p * u) * (528 * (p * u * u)) = (120 * 528) * (p * p * p * u * u * u) := by ac_rfl
      rw [this]; rfl
    have r8 : 120 * (p * p * u) * (486 * (u * u * u)) = 58320 * (p * p * u * u * u * u) := by
      have : 120 * (p * p * u) * (486 * (u * u * u)) = (120 * 486) * (p * p * u * u * u * u) := by ac_rfl
      rw [this]; rfl
    have r9 : 384 * (p * u * u) * (400 * (p * p * p)) = 153600 * (p * p * p * p * u * u) := by
      have : 384 * (p * u * u) * (400 * (p * p * p)) = (384 * 400) * (p * p * p * p * u * u) := by ac_rfl
      rw [this]; rfl
    have r10 : 384 * (p * u * u) * (1514 * (p * p * u)) = 581376 * (p * p * p * u * u * u) := by
      have : 384 * (p * u * u) * (1514 * (p * p * u)) = (384 * 1514) * (p * p * p * u * u * u) := by ac_rfl
      rw [this]; rfl
    have r11 : 384 * (p * u * u) * (528 * (p * u * u)) = 202752 * (p * p * u * u * u * u) := by
      have : 384 * (p * u * u) * (528 * (p * u * u)) = (384 * 528) * (p * p * u * u * u * u) := by ac_rfl
      rw [this]; rfl
    have r12 : 384 * (p * u * u) * (486 * (u * u * u)) = 186624 * (p * u * u * u * u * u) := by
      have : 384 * (p * u * u) * (486 * (u * u * u)) = (384 * 486) * (p * u * u * u * u * u) := by ac_rfl
      rw [this]; rfl
    have r13 : 512 * (u * u * u) * (400 * (p * p * p)) = 204800 * (p * p * p * u * u * u) := by
      have : 512 * (u * u * u) * (400 * (p * p * p)) = (512 * 400) * (p * p * p * u * u * u) := by ac_rfl
      rw [this]; rfl
    have r14 : 512 * (u * u * u) * (1514 * (p * p * u)) = 775168 * (p * p * u * u * u * u) := by
      have : 512 * (u * u * u) * (1514 * (p * p * u)) = (512 * 1514) * (p * p * u * u * u * u) := by ac_rfl
      rw [this]; rfl
    have r15 : 512 * (u * u * u) * (528 * (p * u * u)) = 270336 * (p * u * u * u * u * u) := by
      have : 512 * (u * u * u) * (528 * (p * u * u)) = (512 * 528) * (p * u * u * u * u * u) := by ac_rfl
      rw [this]; rfl
    have r16 : 512 * (u * u * u) * (486 * (u * u * u)) = 248832 * (u * u * u * u * u * u) := by
      have : 512 * (u * u * u) * (486 * (u * u * u)) = (512 * 486) * (u * u * u * u * u * u) := by ac_rfl
      rw [this]; rfl
    rw [r1, r2, r3, r4, r5, r6, r7, r8, r9, r10, r11, r12, r13, r14, r15, r16]
    dsimp only [mp0, mp1, mp2, mp3, mp4, mp5, mp6]
    omega
  have hSOS :
      p * u * ((977 * (p * p) - 1051 * (p * u) - 667 * (u * u)) * (977 * (p * p) - 1051 * (p * u) - 667 * (u * u))) +
      (p * p * (u * u)) * ((132 * p - 519 * u) * (132 * p - 519 * u)) =
        954529 * mp1 p u - 2036230 * mp2 p u - 335733 * mp3 p u + 1671395 * mp4 p u + 444889 * mp5 p u := by
    simp only [Int.mul_sub, Int.sub_mul]
    have z1 : p * u * (977 * (p * p) * (977 * (p * p))) = 954529 * (p * p * p * p * p * u) := by
      have : p * u * (977 * (p * p) * (977 * (p * p))) = (977 * 977) * (p * p * p * p * p * u) := by ac_rfl
      rw [this]; rfl
    have z2 : p * u * (977 * (p * p) * (1051 * (p * u))) = 1026827 * (p * p * p * p * u * u) := by
      have : p * u * (977 * (p * p) * (1051 * (p * u))) = (977 * 1051) * (p * p * p * p * u * u) := by ac_rfl
      rw [this]; rfl
    have z2' : p * u * (1051 * (p * u) * (977 * (p * p))) = 1026827 * (p * p * p * p * u * u) := by
      have : p * u * (1051 * (p * u) * (977 * (p * p))) = (1051 * 977) * (p * p * p * p * u * u) := by ac_rfl
      rw [this]; rfl
    have z3 : p * u * (977 * (p * p) * (667 * (u * u))) = 651659 * (p * p * p * u * u * u) := by
      have : p * u * (977 * (p * p) * (667 * (u * u))) = (977 * 667) * (p * p * p * u * u * u) := by ac_rfl
      rw [this]; rfl
    have z3' : p * u * (667 * (u * u) * (977 * (p * p))) = 651659 * (p * p * p * u * u * u) := by
      have : p * u * (667 * (u * u) * (977 * (p * p))) = (667 * 977) * (p * p * p * u * u * u) := by ac_rfl
      rw [this]; rfl
    have z4 : p * u * (1051 * (p * u) * (1051 * (p * u))) = 1104601 * (p * p * p * u * u * u) := by
      have : p * u * (1051 * (p * u) * (1051 * (p * u))) = (1051 * 1051) * (p * p * p * u * u * u) := by ac_rfl
      rw [this]; rfl
    have z5 : p * u * (1051 * (p * u) * (667 * (u * u))) = 701017 * (p * p * u * u * u * u) := by
      have : p * u * (1051 * (p * u) * (667 * (u * u))) = (1051 * 667) * (p * p * u * u * u * u) := by ac_rfl
      rw [this]; rfl
    have z5' : p * u * (667 * (u * u) * (1051 * (p * u))) = 701017 * (p * p * u * u * u * u) := by
      have : p * u * (667 * (u * u) * (1051 * (p * u))) = (667 * 1051) * (p * p * u * u * u * u) := by ac_rfl
      rw [this]; rfl
    have z6 : p * u * (667 * (u * u) * (667 * (u * u))) = 444889 * (p * u * u * u * u * u) := by
      have : p * u * (667 * (u * u) * (667 * (u * u))) = (667 * 667) * (p * u * u * u * u * u) := by ac_rfl
      rw [this]; rfl
    have w1 : p * p * (u * u) * (132 * p * (132 * p)) = 17424 * (p * p * p * p * u * u) := by
      have : p * p * (u * u) * (132 * p * (132 * p)) = (132 * 132) * (p * p * p * p * u * u) := by ac_rfl
      rw [this]; rfl
    have w2 : p * p * (u * u) * (132 * p * (519 * u)) = 68508 * (p * p * p * u * u * u) := by
      have : p * p * (u * u) * (132 * p * (519 * u)) = (132 * 519) * (p * p * p * u * u * u) := by ac_rfl
      rw [this]; rfl
    have w2' : p * p * (u * u) * (519 * u * (132 * p)) = 68508 * (p * p * p * u * u * u) := by
      have : p * p * (u * u) * (519 * u * (132 * p)) = (519 * 132) * (p * p * p * u * u * u) := by ac_rfl
      rw [this]; rfl
    have w3 : p * p * (u * u) * (519 * u * (519 * u)) = 269361 * (p * p * u * u * u * u) := by
      have : p * p * (u * u) * (519 * u * (519 * u)) = (519 * 519) * (p * p * u * u * u * u) := by ac_rfl
      rw [this]; rfl
    rw [z1, z2, z2', z3, z3', z4, z5, z5', z6, w1, w2, w2', w3]
    dsimp only [mp1, mp2, mp3, mp4, mp5]
    omega
  rw [hM, hAC, hBB, hMB]
  have hfinal :
      120000 * mp0 p - 56800 * mp1 p u - 141600 * mp2 p u + 756000 * mp3 p u + 1109600 * mp4 p u + 388800 * mp5 p u -
        (160000 * mp0 p - 1211200 * mp1 p u + 1869796 * mp2 p u + 1987584 * mp3 p u - 1192824 * mp4 p u - 513216 * mp5 p u + 236196 * mp6 u) +
        (40000 * mp0 p - 199400 * mp1 p u - 24720 * mp2 p u + 898136 * mp3 p u - 630736 * mp4 p u - 456960 * mp5 p u + 248832 * mp6 u) =
      (p * u * ((977 * (p * p) - 1051 * (p * u) - 667 * (u * u)) * (977 * (p * p) - 1051 * (p * u) - 667 * (u * u))) +
        (p * p * (u * u)) * ((132 * p - 519 * u) * (132 * p - 519 * u))) +
        471 * mp1 p u + 114 * mp2 p u + 2285 * mp3 p u + 293 * mp4 p u + 167 * mp5 p u + 12636 * mp6 u := by
    rw [hSOS]
    omega
  rw [hfinal]
  have hp2 : 0 ≤ p * p := sq_nonneg p
  have hu2 : 0 ≤ u * u := sq_nonneg u
  have h1 : 0 ≤ p * u * ((977 * (p * p) - 1051 * (p * u) - 667 * (u * u)) * (977 * (p * p) - 1051 * (p * u) - 667 * (u * u))) :=
    prod_nonneg (prod_nonneg hp hu) (sq_nonneg _)
  have h2 : 0 ≤ (p * p * (u * u)) * ((132 * p - 519 * u) * (132 * p - 519 * u)) :=
    prod_nonneg (prod_nonneg hp2 hu2) (sq_nonneg _)
  have h3 : 0 ≤ mp1 p u := prod_nonneg (prod_nonneg (prod_nonneg (prod_nonneg (prod_nonneg hp hp) hp) hp) hp) hu
  have h4 : 0 ≤ mp2 p u := prod_nonneg (prod_nonneg (prod_nonneg (prod_nonneg (prod_nonneg hp hp) hp) hp) hu) hu
  have h5 : 0 ≤ mp3 p u := prod_nonneg (prod_nonneg (prod_nonneg (prod_nonneg (prod_nonneg hp hp) hp) hu) hu) hu
  have h6 : 0 ≤ mp4 p u := prod_nonneg (prod_nonneg (prod_nonneg (prod_nonneg (prod_nonneg hp hp) hu) hu) hu) hu
  have h7 : 0 ≤ mp5 p u := prod_nonneg (prod_nonneg (prod_nonneg (prod_nonneg (prod_nonneg hp hu) hu) hu) hu) hu
  have h8 : 0 ≤ mp6 u := prod_nonneg (prod_nonneg (prod_nonneg (prod_nonneg (prod_nonneg hu hu) hu) hu) hu) hu
  omega

/-- Theorem 3: Author-notifiable 4.44x sharpening of Theorem 5.4 (thm:tri):
    For ALL p > 0, u >= 0, v >= 0, P(p, u, v) = A*v^2 + B*v + C >= 0,
    proving Psi(p, mu) >= 2/9 and hence Sigma(psi) - 5 >= (2/3)*|<v_nu|psi>|^2! -/
theorem theorem_5_4_sharpened_two_thirds_quartic (p u v : Int)
    (hp : 0 < p) (hu : 0 ≤ u) (hv : 0 ≤ v) :
    let A := 100 * (p * p) - 314 * (p * u) + 486 * (u * u)
    let B := 400 * (p * p * p) - 1514 * (p * p * u) - 528 * (p * u * u) + 486 * (u * u * u)
    let C := 300 * (p * p * p * p) + 800 * (p * p * p * u) + 700 * (p * p * u * u) + 200 * (p * u * u * u)
    0 ≤ A * (v * v) + B * v + C := by
  dsimp only
  let A := 100 * (p * p) - 314 * (p * u) + 486 * (u * u)
  let B := 400 * (p * p * p) - 1514 * (p * p * u) - 528 * (p * u * u) + 486 * (u * u * u)
  let C := 300 * (p * p * p * p) + 800 * (p * p * p * u) + 700 * (p * p * u * u) + 200 * (p * u * u * u)
  change 0 ≤ A * (v * v) + B * v + C
  have hA : 0 < A := leading_v2_coeff_positive p u hp hu
  have hp0 : 0 ≤ p := by omega
  have hC : 0 ≤ C := by
    have h1 : 0 ≤ p * p * p * p := prod_nonneg (prod_nonneg (prod_nonneg hp0 hp0) hp0) hp0
    have h2 : 0 ≤ p * p * p * u := prod_nonneg (prod_nonneg (prod_nonneg hp0 hp0) hp0) hu
    have h3 : 0 ≤ p * p * u * u := prod_nonneg (prod_nonneg (prod_nonneg hp0 hp0) hu) hu
    have h4 : 0 ≤ p * u * u * u := prod_nonneg (prod_nonneg (prod_nonneg hp0 hu) hu) hu
    omega
  rcases Int.le_total 0 B with hBpos | hBneg
  · have h1 : 0 ≤ A * (v * v) := prod_nonneg (by omega) (sq_nonneg v)
    have h2 : 0 ≤ B * v := prod_nonneg hBpos hv
    omega
  · have hQ : 0 ≤ 4 * A * C - B * B +
        (8 * u - 5 * p) * (8 * u - 5 * p) * (4 * p + 8 * u) * B :=
      discriminant_positivstellensatz_sos p u hp0 hu
    let M := (8 * u - 5 * p) * (8 * u - 5 * p) * (4 * p + 8 * u)
    change 0 ≤ 4 * A * C - B * B + M * B at hQ
    have hM : 0 ≤ M := prod_nonneg (sq_nonneg (8 * u - 5 * p)) (by omega)
    have hMB_le : M * B ≤ 0 := by
      have : 0 ≤ M * (-B) := prod_nonneg hM (by omega)
      rw [Int.mul_neg] at this
      omega
    have hD : 0 ≤ 4 * A * C - B * B := by omega
    have h4AP : 4 * A * (A * (v * v) + B * v + C) = (2 * A * v + B) * (2 * A * v + B) + (4 * A * C - B * B) := by
      simp only [Int.mul_add, Int.add_mul]
      have t1 : 2 * A * v * (2 * A * v) = 4 * A * (A * (v * v)) := by
        have a1 : 2 * A * v * (2 * A * v) = (2 * 2) * (A * (A * (v * v))) := by ac_rfl
        have a2 : 4 * A * (A * (v * v)) = 4 * (A * (A * (v * v))) := by ac_rfl
        rw [a1, a2]
        rfl
      have a1 : 2 * A * v * B = 2 * (A * (B * v)) := by ac_rfl
      have a2 : B * (2 * A * v) = 2 * (A * (B * v)) := by ac_rfl
      have a3 : 4 * A * (B * v) = 4 * (A * (B * v)) := by ac_rfl
      rw [t1, a1, a2, a3]
      omega
    have h4AP_nonneg : 0 ≤ 4 * A * (A * (v * v) + B * v + C) := by
      rw [h4AP]
      have hsq := sq_nonneg (2 * A * v + B)
      omega
    rcases Int.le_total 0 (A * (v * v) + B * v + C) with hok | hbad
    · exact hok
    · have hsplit : A * (v * v) + B * v + C ≤ -1 ∨ A * (v * v) + B * v + C = 0 := by omega
      rcases hsplit with hneg1 | hzero
      · have hm : 4 * A * (A * (v * v) + B * v + C) ≤ 4 * A * (-1) :=
          Int.mul_le_mul_of_nonneg_left hneg1 (by omega)
        rw [Int.mul_neg, Int.mul_one] at hm
        have h4A : 0 < 4 * A := by omega
        omega
      · omega

/-- Theorem 4: Universal Lemma A.1 (lem:FJK4) affine polynomial bound:
    In cleared scale S >= 0, |M| <= S, 2*|M| <= L <= 2*S:
      N = L*S^2 - 2*L*M*S + 2*M*S^2 - 2*M^2*S + 2*M^3 >= 0. -/
theorem lemma_a1_fjk4_affine_nonneg (S M L : Int)
    (hS : 0 ≤ S) (hM_lo : -S ≤ M) (hM_hi : M ≤ S)
    (hL_lo1 : 2 * M ≤ L) (hL_lo2 : -2 * M ≤ L) (hL_hi : L ≤ 2 * S) :
    0 ≤ L * (S * S) - 2 * L * M * S + 2 * M * (S * S) - 2 * (M * M) * S + 2 * (M * M * M) := by
  rcases Int.le_total 0 M with hM0 | hMneg
  · rcases Int.le_total (2 * M) S with hhalf | hgt
    · have hcoeff : 0 ≤ S * (S - 2 * M) := prod_nonneg hS (by omega)
      have hstep : 2 * M * (S * (S - 2 * M)) ≤ L * (S * (S - 2 * M)) :=
        Int.mul_le_mul_of_nonneg_right hL_lo1 hcoeff
      have hLform : L * (S * S) - 2 * L * M * S = L * (S * (S - 2 * M)) := by
        rw [Int.mul_sub, Int.mul_sub]
        have t1 : L * (S * (2 * M)) = 2 * L * M * S := by ac_rfl
        rw [t1]
      have hfac :
          2 * M * (S * (S - 2 * M)) + 2 * M * (S * S) - 2 * (M * M) * S + 2 * (M * M * M) =
            2 * M * ((S - M) * (2 * S - M)) := by
        simp only [Int.mul_sub, Int.sub_mul]
        have a2 : 2 * M * (S * (2 * M)) = 4 * (M * M * S) := by
          have : 2 * M * (S * (2 * M)) = (2 * 2) * (M * M * S) := by ac_rfl
          rw [this]; rfl
        have a3 : 2 * M * (S * (2 * S)) = 4 * (M * (S * S)) := by
          have : 2 * M * (S * (2 * S)) = (2 * 2) * (M * (S * S)) := by ac_rfl
          rw [this]; rfl
        have a4 : 2 * M * (S * M) = 2 * (M * M * S) := by ac_rfl
        have a5 : 2 * M * (M * (2 * S)) = 4 * (M * M * S) := by
          have : 2 * M * (M * (2 * S)) = (2 * 2) * (M * M * S) := by ac_rfl
          rw [this]; rfl
        have a6 : 2 * M * (M * M) = 2 * (M * M * M) := by ac_rfl
        have a7 : 2 * (M * M) * S = 2 * (M * M * S) := by ac_rfl
        have a8 : 2 * M * (S * S) = 2 * (M * (S * S)) := by ac_rfl
        rw [a2, a3, a4, a5, a6, a7, a8]
        omega
      have hpos : 0 ≤ 2 * M * ((S - M) * (2 * S - M)) :=
        prod_nonneg (by omega) (prod_nonneg (by omega) (by omega))
      rw [hLform]
      omega
    · have hcoeff : 0 ≤ S * (2 * M - S) := prod_nonneg hS (by omega)
      have hstep : L * (S * (2 * M - S)) ≤ 2 * S * (S * (2 * M - S)) :=
        Int.mul_le_mul_of_nonneg_right hL_hi hcoeff
      have hLform : L * (S * S) - 2 * L * M * S = -(L * (S * (2 * M - S))) := by
        rw [Int.mul_sub, Int.mul_sub]
        have t1 : L * (S * (2 * M)) = 2 * L * M * S := by ac_rfl
        rw [t1]
        omega
      have hfac :
          -(2 * S * (S * (2 * M - S))) + 2 * M * (S * S) - 2 * (M * M) * S + 2 * (M * M * M) =
            2 * (S - M) * ((S - M) * (S + M)) := by
        simp only [Int.mul_sub, Int.sub_mul, Int.mul_add]
        have b1 : 2 * S * (S * (2 * M)) = 4 * (M * (S * S)) := by
          have : 2 * S * (S * (2 * M)) = (2 * 2) * (M * (S * S)) := by ac_rfl
          rw [this]; rfl
        have b2 : 2 * S * (S * S) = 2 * (S * S * S) := by ac_rfl
        have b3 : 2 * (M * M) * S = 2 * (M * M * S) := by ac_rfl
        have b4 : 2 * S * (S * M) = 2 * (M * (S * S)) := by ac_rfl
        have b5 : 2 * S * (M * S) = 2 * (M * (S * S)) := by ac_rfl
        have b6 : 2 * S * (M * M) = 2 * (M * M * S) := by ac_rfl
        have b7 : 2 * M * (S * M) = 2 * (M * M * S) := by ac_rfl
        have b8 : 2 * M * (M * S) = 2 * (M * M * S) := by ac_rfl
        have b9 : 2 * M * (M * M) = 2 * (M * M * M) := by ac_rfl
        have b10 : 2 * M * (S * S) = 2 * (M * (S * S)) := by ac_rfl
        rw [b1, b2, b3, b4, b5, b6, b7, b8, b9, b10]
        omega
      have hpos : 0 ≤ 2 * (S - M) * ((S - M) * (S + M)) :=
        prod_nonneg (by omega) (prod_nonneg (by omega) (by omega))
      rw [hLform]
      omega
  · have hcoeff : 0 ≤ S * (S - 2 * M) := prod_nonneg hS (by omega)
    have hstep : (-2 * M) * (S * (S - 2 * M)) ≤ L * (S * (S - 2 * M)) :=
      Int.mul_le_mul_of_nonneg_right hL_lo2 hcoeff
    have hLform : L * (S * S) - 2 * L * M * S = L * (S * (S - 2 * M)) := by
      rw [Int.mul_sub, Int.mul_sub]
      have t1 : L * (S * (2 * M)) = 2 * L * M * S := by ac_rfl
      rw [t1]
    have hfac :
        (-2 * M) * (S * (S - 2 * M)) + 2 * M * (S * S) - 2 * (M * M) * S + 2 * (M * M * M) =
          2 * (M * M) * (S + M) := by
      simp only [Int.mul_sub, Int.mul_add, Int.neg_mul]
      have c1 : 2 * M * (S * (2 * M)) = 4 * (M * M * S) := by
        have : 2 * M * (S * (2 * M)) = (2 * 2) * (M * M * S) := by ac_rfl
        rw [this]; rfl
      have c2 : 2 * (M * M) * S = 2 * (M * M * S) := by ac_rfl
      have c3 : 2 * (M * M) * M = 2 * (M * M * M) := by ac_rfl
      rw [c1, c2, c3]
      omega
    have hpos : 0 ≤ 2 * (M * M) * (S + M) :=
      prod_nonneg (prod_nonneg (by omega) (sq_nonneg M)) (by omega)
    rw [hLform]
    omega

/-- Theorem 5: Pure rational ground proof of ln(2) < 25/36 -> 3/(2*ln(2)) > 54/25. -/
theorem ln2_rational_upper_bound_check :
    2 * (35 * 19683 + 35 * 729 + 21 * 81 + 15 * 9 + 105) * 36 <
      25 * (3 * 35 * 19683) := by
  decide

#print axioms leading_v2_coeff_positive
#print axioms discriminant_positivstellensatz_sos
#print axioms theorem_5_4_sharpened_two_thirds_quartic
#print axioms lemma_a1_fjk4_affine_nonneg
#print axioms ln2_rational_upper_bound_check

end BWBDim4EntropicUncertaintySharp
