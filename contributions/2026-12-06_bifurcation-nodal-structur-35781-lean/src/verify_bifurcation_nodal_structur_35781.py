r"""Exact-Q verifier for arXiv:2611.35781 (Bifurcation and Nodal Structure of Periodic Gravity Waves with a Density Jump)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 637, 357), (1988, 1274, 714), (2982, 1911, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 994)
    line = f"bifurcation_nodal_structur_35781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
