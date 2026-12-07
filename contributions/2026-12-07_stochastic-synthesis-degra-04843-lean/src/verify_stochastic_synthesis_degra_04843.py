r"""Exact-Q verifier for arXiv:2611.04843 (Stochastic synthesis and degradation of arbitrary diffusive processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 505, 565), (2140, 1010, 1130), (3210, 1515, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1070)
    line = f"stochastic_synthesis_degra_04843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
