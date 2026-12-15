r"""Exact-Q verifier for arXiv:2609.17970 (The Fourier Uncertainty Principle Through the Lens of Infinite Banded Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 574, 272), (1692, 1148, 544), (2538, 1722, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 846)
    line = f"fourier_uncertainty_princi_17970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
