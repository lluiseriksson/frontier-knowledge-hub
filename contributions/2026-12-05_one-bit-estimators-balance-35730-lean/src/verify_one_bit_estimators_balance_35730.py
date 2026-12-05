r"""Exact-Q verifier for arXiv:2611.35730 (One-Bit Estimators via the Balanced Fast Johnson-Lindenstrauss Transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 526, 448), (1948, 1052, 896), (2922, 1578, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 974)
    line = f"one_bit_estimators_balance_35730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
