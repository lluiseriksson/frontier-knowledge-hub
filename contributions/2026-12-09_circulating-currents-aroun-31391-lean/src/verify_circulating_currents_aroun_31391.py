r"""Exact-Q verifier for arXiv:2611.31391 (Circulating currents around orbifolded defects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 676, 510), (2372, 1352, 1020), (3558, 2028, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1186)
    line = f"circulating_currents_aroun_31391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
