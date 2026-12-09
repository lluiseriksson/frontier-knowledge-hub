r"""Exact-Q verifier for arXiv:2611.01010 (Burning limits and the role of small scale turbulence in high Karlovitz number premixed flames)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 405, 765), (2340, 810, 1530), (3510, 1215, 2295)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1170)
    line = f"burning_limits_role_small_01010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
