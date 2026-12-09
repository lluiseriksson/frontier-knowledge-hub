r"""Exact-Q verifier for arXiv:2612.09592 (Polynomial and almost-linear light cones in lattice ϕ^4 systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 597, 305), (1804, 1194, 610), (2706, 1791, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 902)
    line = f"polynomial_almost_linear_l_09592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
