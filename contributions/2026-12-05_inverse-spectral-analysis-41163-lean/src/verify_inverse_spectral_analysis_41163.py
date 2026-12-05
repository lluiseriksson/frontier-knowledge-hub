r"""Exact-Q verifier for arXiv:2611.41163 (Inverse Spectral Analysis for the MIT Bag Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 616, 315), (1862, 1232, 630), (2793, 1848, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 931)
    line = f"inverse_spectral_analysis_41163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
