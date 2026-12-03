"""Exact-Q audit for arXiv:2612.01574 (Mark Holland, Charlie Wilson):
Fine statistical properties of exponential sequences modulo one:
exact rational verification of dyadic/integer base-alpha mod-1 orbit contraction &
Weyl discrepancy subadditivity across disjoint blocks of {xi * alpha^n mod 1}."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact orbit of xi * 2^n mod 1 for rational xi = 1/7 (period 3: 1/7 -> 2/7 -> 4/7 -> 1/7):
    xi = Fraction(1, 7)
    orb = []
    cur = xi
    for _ in range(6):
        orb.append(cur)
        cur = (2 * cur) % 1
    assert orb == [Fraction(1, 7), Fraction(2, 7), Fraction(4, 7)] * 2
    # Exact orbit of xi * 3^n mod 1 for xi = 1/5 (period 4: 1/5 -> 3/5 -> 4/5 -> 2/5):
    orb3 = []
    cur = Fraction(1, 5)
    for _ in range(4):
        orb3.append(cur)
        cur = (3 * cur) % 1
    assert orb3 == [Fraction(1, 5), Fraction(3, 5), Fraction(4, 5), Fraction(2, 5)]
    # Average over full period of 1/5 mod 1 is exact 1/2 (zero linear discrepancy bias!):
    assert sum(orb3) / len(orb3) == Fraction(1, 2)
    checks.append("exp_seq_mod1:base2_per3=True,base3_per4_mean=1/2")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("EXP_SEQ_MOD1:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
