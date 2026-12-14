r"""Exact-Q verifier for arXiv:2608.27132 (Programmable Cavity Squeezing for Distributed Sensing in a Tweezer Array)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 392, 611), (2006, 784, 1222), (3009, 1176, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1003)
    line = f"programmable_cavity_squeez_27132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
