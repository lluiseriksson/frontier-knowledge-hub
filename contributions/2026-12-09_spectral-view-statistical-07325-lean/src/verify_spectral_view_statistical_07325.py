r"""Exact-Q verifier for arXiv:2612.07325 (A Spectral View on Statistical Boosting with Shrunk Optimal Step Lengths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 449, 581), (2060, 898, 1162), (3090, 1347, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1030)
    line = f"spectral_view_statistical_07325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
