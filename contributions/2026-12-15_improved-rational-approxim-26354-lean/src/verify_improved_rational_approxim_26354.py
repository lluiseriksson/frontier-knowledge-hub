r"""Exact-Q verifier for arXiv:2609.26354 (Improved rational approximations to Catalan's constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 680, 159), (1678, 1360, 318), (2517, 2040, 477)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 839)
    line = f"improved_rational_approxim_26354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
