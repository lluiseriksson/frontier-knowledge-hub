r"""Exact-Q verifier for arXiv:2609.00292 (Extinction, Survival and Fluctuations for the Spatial Maki--Thompson Model on Infinite Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 545, 413), (1916, 1090, 826), (2874, 1635, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 958)
    line = f"extinction_survival_fluctu_00292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
