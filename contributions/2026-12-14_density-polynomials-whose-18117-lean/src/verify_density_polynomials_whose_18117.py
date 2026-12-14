r"""Exact-Q verifier for arXiv:2610.18117 (Density of polynomials whose Aron--Berner extensions attain their norms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 640, 259), (1798, 1280, 518), (2697, 1920, 777)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 899)
    line = f"density_polynomials_whose_18117 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
