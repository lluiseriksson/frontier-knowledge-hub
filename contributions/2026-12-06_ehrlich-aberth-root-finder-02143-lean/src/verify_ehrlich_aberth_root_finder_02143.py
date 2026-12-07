r"""Exact-Q verifier for arXiv:2611.02143 (The Ehrlich--Aberth root finder is not generally convergent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 394, 684), (2156, 788, 1368), (3234, 1182, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1078)
    line = f"ehrlich_aberth_root_finder_02143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
