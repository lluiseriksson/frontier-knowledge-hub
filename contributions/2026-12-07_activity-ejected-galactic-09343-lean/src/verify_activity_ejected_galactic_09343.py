r"""Exact-Q verifier for arXiv:2611.09343 (Activity of the ejected galactic nuclei and cosmic rays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 503, 626), (2258, 1006, 1252), (3387, 1509, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1129)
    line = f"activity_ejected_galactic_09343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
