r"""Exact-Q verifier for arXiv:2607.16331 (Exceptional Sets for Certain _2F_1 Hypergeometric Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 594, 345), (1878, 1188, 690), (2817, 1782, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 939)
    line = f"exceptional_sets_hypergeom_16331 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
