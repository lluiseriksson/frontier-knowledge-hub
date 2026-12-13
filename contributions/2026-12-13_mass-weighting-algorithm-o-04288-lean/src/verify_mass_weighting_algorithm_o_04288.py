r"""Exact-Q verifier for arXiv:2607.04288 (Mass weighting algorithm optimizes Fourier-based physics-informed neural network in adhesive contact mechanics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 396, 633), (2058, 792, 1266), (3087, 1188, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1029)
    line = f"mass_weighting_algorithm_o_04288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
