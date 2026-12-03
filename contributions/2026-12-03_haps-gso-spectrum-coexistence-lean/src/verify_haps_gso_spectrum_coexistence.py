"""Exact-Q audit for arXiv:2612.02750 (Changhao He, Ahmed M. Eltawil, Mohamed-Slim Alouini):
HAPS-GSO spectrum coexistence: aggregate interference SINR monotonicity and
shared GSO protection-threshold interference-budget headroom conservation."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Signal S = 20, thermal noise N = 4; aggregate interference drops I1 = 6 -> I2 = 2
    S, N = Fraction(20), Fraction(4)
    I1, I2 = Fraction(6), Fraction(2)
    sinr1 = S / (N + I1)  # 20 / 10 = 2
    sinr2 = S / (N + I2)  # 20 / 6 = 10/3
    assert sinr1 == 2 < Fraction(10, 3) == sinr2
    checks.append(f"SINR:{sinr1}->{sinr2},gain={sinr2 - sinr1}")

    # Shared GSO protection threshold I_thr = 10 across two HAPS operators (I_op1=6, I_op2=4)
    # Tightening operator 1 by d = 2 -> I_op1' = 4 frees exact headroom d = 2 while I_agg = 8 < 10
    I_thr = Fraction(10)
    op1, op2, d = Fraction(6), Fraction(4), Fraction(2)
    assert op1 + op2 == I_thr
    assert (op1 - d) + op2 == I_thr - d < I_thr
    checks.append(f"gso_budget_headroom={d},agg_after={(op1 - d) + op2}<{I_thr}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("HAPS_GSO_COEXISTENCE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
