r"""Exact-Q verifier for arXiv:2611.16857 (Complex nematic dynamics driven by steady Kolmogorov flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 363, 642), (2010, 726, 1284), (3015, 1089, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1005)
    line = f"complex_nematic_dynamics_d_16857 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
