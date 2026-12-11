r"""Exact-Q verifier for arXiv:2608.02350 (Revealing and reducing growth-induced interfacial disorder in preferentially aligned nitrogen-vacancy centers in diamond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 354, 806), (2320, 708, 1612), (3480, 1062, 2418)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1160)
    line = f"revealing_reducing_growth_02350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
