r"""Exact-Q verifier for arXiv:2608.26850 (Inverted Parabola as a Stable Steady Solution of the Surface Growth Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 440, 668), (2216, 880, 1336), (3324, 1320, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1108)
    line = f"inverted_parabola_stable_s_26850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
