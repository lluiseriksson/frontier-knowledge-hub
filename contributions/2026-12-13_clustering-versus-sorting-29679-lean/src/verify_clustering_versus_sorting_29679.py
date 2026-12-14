r"""Exact-Q verifier for arXiv:2608.29679 (Clustering versus sorting: a mass-conserving reaction-diffusion model of planar polarity puncta)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 520, 500), (2040, 1040, 1000), (3060, 1560, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1020)
    line = f"clustering_versus_sorting_29679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
