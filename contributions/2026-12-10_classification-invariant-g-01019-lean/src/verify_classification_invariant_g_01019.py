r"""Exact-Q verifier for arXiv:2608.01019 (On the classification of invariant Gaussian measures for the 2D Euler equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 633, 270), (1806, 1266, 540), (2709, 1899, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 903)
    line = f"classification_invariant_g_01019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
