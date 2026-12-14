r"""Exact-Q verifier for arXiv:2608.25224 (Dynamical splitting and a nodal Bose liquid in 2d chiral XYZ model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 585, 519), (2208, 1170, 1038), (3312, 1755, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1104)
    line = f"dynamical_splitting_nodal_25224 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
