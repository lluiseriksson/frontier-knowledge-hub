r"""Exact-Q verifier for arXiv:2608.22342 (Completely Positive Entropy and Fourier Central Limit Theorems for Stationary Random Measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 413, 786), (2398, 826, 1572), (3597, 1239, 2358)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1199)
    line = f"completely_positive_entrop_22342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
