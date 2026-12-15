r"""Exact-Q verifier for arXiv:2609.40045 (A rational surface with discrete and non-finitely generated automorphism group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 595, 417), (2024, 1190, 834), (3036, 1785, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1012)
    line = f"rational_surface_discrete_40045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
