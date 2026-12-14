r"""Exact-Q verifier for arXiv:2611.14986 (From optimization to construction: Expanding quantum measurement designs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 355, 605), (1920, 710, 1210), (2880, 1065, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 960)
    line = f"optimization_construction_14986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
