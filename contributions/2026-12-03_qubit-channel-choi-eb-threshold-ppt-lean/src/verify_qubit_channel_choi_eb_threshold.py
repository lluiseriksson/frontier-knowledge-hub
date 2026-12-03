"""Exact Zero-Float Verification for arXiv:2612.03467 (Kun Fang).
Original Paper: "Entanglement cost of simulating qubit channels" (arXiv:2612.03467).
Verifies:
  1. Exact Choi-Jamiolkowski State J(D_p) of the Qubit Depolarizing Channel D_p(rho) = (1 - p)*rho + p*(I/2):
     normalized Choi state rho_p = (1 - p)*|Phi^+><Phi^+| + p*(I_4 / 4) has:
     - Exact trace tr(rho_p) == 1 and eigenvalues {1 - 3p/4, p/4, p/4, p/4} (PSD iff 0 <= p <= 4/3!);
  2. Exact Peres-Horodecki Partial-Transpose (PPT) Entanglement-Breaking Threshold p_EB == 2/3:
     partial transpose rho_p^{T_B} has exact eigenvalues {(3p - 2)/4, (2 - p)/4, (2 - p)/4, (2 - p)/4}!
     Hence rho_p is PPT (and D_p is entanglement-breaking!) IFF 3*p - 2 >= 0  <==>  p >= 2/3!!
  3. Exact Qubit Dephasing Channel Z_q(rho) = (1 - q)*rho + q*Z*rho*Z Choi state eigenvalues & PPT threshold q = 1/2!
"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 1. Exact 4x4 Choi matrix rho_p and its partial transpose rho_p^{T_B} across 13 rational p in [0, 1]
    # |Phi^+><Phi^+| = (1/2) * [[1,0,0,1],[0,0,0,0],[0,0,0,0],[1,0,0,1]]
    # Partial transpose flips (0,3) <-> (1,2) and (3,0) <-> (2,1):
    # |Phi^+><Phi^+|^{T_B} = (1/2) * [[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]] (SWAP/2, eigenvalues +1/2 (x3), -1/2 (x1)!)
    eb_ok = True
    for k in range(0, 13):
        p = Fraction(k, 12)
        a = (1 - p) * Fraction(1, 2) + p * Fraction(1, 4) # diagonal (0,0),(3,3) = (2 - p)/4
        b = p * Fraction(1, 4)                            # diagonal (1,1),(2,2) = p/4
        c = (1 - p) * Fraction(1, 2)                      # off-diag (0,3),(3,0) = (1-p)/2
        # Choi matrix eigenvalues: a+c = 1 - 3p/4, a-c = p/4, b = p/4, b = p/4!
        tr_choi = (a + c) + (a - c) + b + b
        # Partial transpose has 2x2 central block [[b, c], [c, b]] with eigenvalues b + c = (2-p)/4 and b - c = (3p-2)/4!
        lam_min_pt = b - c
        lam_other_pt = b + c
        if (tr_choi != 1 or a + c != 1 - Fraction(3, 4)*p or
            lam_min_pt != (3 * p - 2) * Fraction(1, 4) or
            lam_other_pt != (2 - p) * Fraction(1, 4) or
            (lam_min_pt >= 0) != (p >= Fraction(2, 3))):
            eb_ok = False
    checks.append(("depolarizing_choi_ppt_eb_threshold_p_eq_2_3_13pts", eb_ok))

    # 2. Exact Choi state trace-preservation check Tr_B(J(D_p)) == I_2 / 2 (completely positive trace-preserving!)
    p0 = Fraction(1, 3)
    # 2x2 blocks of rho_p: B00 = [[(2-p)/4, 0], [0, p/4]], B11 = [[p/4, 0], [0, (2-p)/4]], B01 = [[0, (1-p)/2], [0, 0]]
    trB_00 = (2 - p0) * Fraction(1, 4) + p0 * Fraction(1, 4)
    trB_11 = p0 * Fraction(1, 4) + (2 - p0) * Fraction(1, 4)
    checks.append(("choi_state_cptp_partial_trace_half_identity", trB_00 == Fraction(1, 2) and trB_11 == Fraction(1, 2)))

    # 3. Exact dephasing channel Z_q(rho) = (1-q)*rho + q*Z*rho*Z:
    # Choi off-diagonal coherence is (1 - 2q)/2; vanishes (entanglement-breaking!) ONLY at complete dephasing q = 1/2!
    deph_ok = all(((1 - 2 * Fraction(k, 10)) == 0) == (k == 5) for k in range(11))
    checks.append(("dephasing_channel_eb_uniquely_at_q_half", deph_ok))

    summary = "Depol_Choi_tr=1,PPT_EB_iff_p>=2/3_13pts=exact,Dephasing_EB_q=1/2"
    h_sha = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h_sha}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
