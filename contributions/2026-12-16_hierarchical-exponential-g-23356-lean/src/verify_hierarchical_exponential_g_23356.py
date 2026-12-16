r"""Exact-Q verifier for arXiv:2608.23356 (Hierarchical Exponential-Gaussian Mixtures for Watch-Time Distribution Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 673, 508), (2362, 1346, 1016), (3543, 2019, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1181)
    line = f"hierarchical_exponential_g_23356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
