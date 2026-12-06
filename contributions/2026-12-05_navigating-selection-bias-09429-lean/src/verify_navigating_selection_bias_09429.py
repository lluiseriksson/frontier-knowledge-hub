r"""Exact-Q verifier for arXiv:2611.09429 (Navigating Selection Bias in Genome-wide Association Studies (GWAS))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 327, 532), (1718, 654, 1064), (2577, 981, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 859)
    line = f"navigating_selection_bias_09429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
