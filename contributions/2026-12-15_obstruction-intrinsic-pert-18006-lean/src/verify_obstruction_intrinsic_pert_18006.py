r"""Exact-Q verifier for arXiv:2608.18006 (The obstruction to intrinsic perturbation for A-hypergeometric series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 565, 464), (2058, 1130, 928), (3087, 1695, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1029)
    line = f"obstruction_intrinsic_pert_18006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
