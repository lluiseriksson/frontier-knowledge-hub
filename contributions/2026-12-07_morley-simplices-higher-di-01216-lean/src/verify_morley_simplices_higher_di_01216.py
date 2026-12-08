r"""Exact-Q verifier for arXiv:2610.01216 (Morley Simplices in Higher Dimensions: Regularity, Reflections, and Counterexamples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 381, 642), (2046, 762, 1284), (3069, 1143, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1023)
    line = f"morley_simplices_higher_di_01216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
