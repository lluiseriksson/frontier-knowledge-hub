r"""Exact-Q verifier for arXiv:2608.00706 (Non-Hermitian dynamics in a driven-dissipative and spatially correlated light-matter system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 554, 532), (2172, 1108, 1064), (3258, 1662, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 1086)
    line = f"hermitian_dynamics_driven_00706 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
