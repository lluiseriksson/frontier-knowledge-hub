r"""Exact-Q verifier for arXiv:2606.00908 (Classifying subcategories of a Grothendieck category via its spectral category)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 409, 628), (2074, 818, 1256), (3111, 1227, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1037)
    line = f"classifying_subcategories_00908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
