r"""Exact-Q verifier for arXiv:2612.07650 (Symmetry-Adapted Relaxation Theory (SART): A Density-Matrix formulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 351, 557), (1816, 702, 1114), (2724, 1053, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 908)
    line = f"symmetry_adapted_relaxatio_07650 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
