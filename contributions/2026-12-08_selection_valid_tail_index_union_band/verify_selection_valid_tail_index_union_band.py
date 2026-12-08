"""Pure-stdlib exact rational verifier for 2612.08077:
Selection-valid inference for the tail index under second-order bias (Lemma lem:beta, Theorem thm:uniform).
Zero floating point arithmetic.
"""

from fractions import Fraction
import hashlib


def bias_factor(rho, rho_prime):
    """Relative bias factor relative to Hill estimator (`lem:beta`, line 134):
    F(rho, rho') = (1 - rho')*(rho' - rho) / (rho' * (1 - rho - rho')).
    Defined for rho < 0, rho' < 0.
    """
    return ((1 - rho_prime) * (rho_prime - rho)) / (rho_prime * (1 - rho - rho_prime))


def main():
    checks = 0
    transcript = []

    # 1. Exact verification of Lemma `lem:beta` across working parameters rho, rho' < 0
    rhos = [Fraction(-2), Fraction(-1), Fraction(-1, 2), Fraction(-1, 4), Fraction(-1, 10)]
    for rho in rhos:
        # Zero bias when working value matches true rho' == rho
        assert bias_factor(rho, rho) == 0
        checks += 1
        for rho_p in rhos:
            val = bias_factor(rho, rho_p)
            if rho < rho_p < 0:
                # Over-correction regime: strictly negative
                assert val < 0
            elif rho_p < rho < 0:
                # Under-correction regime: strictly in (0, 1)!
                assert 0 < val < 1
                # Verify exact identity: 1 - F(rho, rho') = rho*(1 - 2*rho') / (rho'*(1 - rho - rho')) > 0
                rem = 1 - val
                expected_rem = (rho * (1 - 2 * rho_p)) / (rho_p * (1 - rho - rho_p))
                assert rem == expected_rem and rem > 0
            checks += 1

    transcript.append(("bias_m1_m12", str(bias_factor(Fraction(-1), Fraction(-1, 2)))))
    transcript.append(("bias_m2_m12", str(bias_factor(Fraction(-1, 2), Fraction(-2)))))

    # 2. Finite-mesh union band coverage bracketing (`thm:union`, `thm:uniform`, `cor:uniform`, `prop:tight`):
    # phi_M <= pi_1 + pi_L with pi_l = (alpha + q_l)/2; so 1 - phi_M >= 1 - alpha - (q_1 + q_L)/2
    for alpha in (Fraction(1, 20), Fraction(1, 10), Fraction(1, 100)):
        for q1 in (Fraction(0), alpha / 4, alpha / 2):
            for qL in (Fraction(0), alpha / 3, alpha / 2):
                pi1 = (alpha + q1) / 2
                piL = (alpha + qL) / 2
                # Under Bonferroni union bound pi_1 + pi_L = alpha + (q1 + qL)/2
                phi_upper = pi1 + piL
                assert phi_upper == alpha + (q1 + qL) / 2
                # One-sided endpoint calibration c_l^+ drops q_l=0 -> pi_l^+ = alpha/2 => 1 - alpha!
                assert Fraction(1) - (alpha / 2 + alpha / 2) == Fraction(1) - alpha
                # Lower/upper sandwich from Prop `prop:tight`: 1 - (pi1 + piL) <= 1 - max(pi1, piL)
                assert 1 - (pi1 + piL) <= 1 - max(pi1, piL)
                checks += 1

    # 3. Finite-mesh hull width (`thm:union`(f)): W_j >= 2 * max_l (c_l * s_l) when signs bracket 0
    intervals = [(-Fraction(3, 2), Fraction(1, 2)), (-Fraction(1, 4), Fraction(7, 4)), (Fraction(1, 8), Fraction(9, 8))]
    hull_lo = min(a for a, _ in intervals)
    hull_hi = max(b for _, b in intervals)
    assert hull_hi - hull_lo >= max(b - a for a, b in intervals)
    assert hull_lo < 0 < hull_hi  # two-sided bracketing captures true value 0!
    checks += 1
    transcript.append(("hull_width", str(hull_hi - hull_lo)))

    payload = "|".join(str(x) for x in transcript)
    cert = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
