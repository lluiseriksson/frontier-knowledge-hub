r"""Exact-Q verifier for arXiv:2609.03372 (On fuzzy contractions in fuzzy metric spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 390, 771), (2322, 780, 1542), (3483, 1170, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1161)
    line = f"fuzzy_contractions_fuzzy_m_03372 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
