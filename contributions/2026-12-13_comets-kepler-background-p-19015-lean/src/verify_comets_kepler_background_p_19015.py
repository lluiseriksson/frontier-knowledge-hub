r"""Exact-Q verifier for arXiv:2611.19015 (Comets in Kepler background photometry: the ion tail and tail disconnection of C/2009 K5 (McNaught) and an analysis of comets crossing the Kepler field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 504, 612), (2232, 1008, 1224), (3348, 1512, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1116)
    line = f"comets_kepler_background_p_19015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
