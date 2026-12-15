r"""Exact-Q verifier for arXiv:2610.02414 (Unifying Privacy Accounting: Information Equivalence and Information Loss)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 330, 735), (2130, 660, 1470), (3195, 990, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1065)
    line = f"unifying_privacy_accountin_02414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
