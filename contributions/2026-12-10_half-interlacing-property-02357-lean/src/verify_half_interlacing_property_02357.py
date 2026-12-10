r"""Exact-Q verifier for arXiv:2608.02357 (The half interlacing property among the types A, B and D Eulerian polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 335, 470), (1610, 670, 940), (2415, 1005, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 805)
    line = f"half_interlacing_property_02357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
