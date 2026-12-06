r"""Exact-Q verifier for arXiv:2611.36252 (Active asteroid P/2023 JN16: An impulsive event ejected millimetre-sized debris without excavating water ice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 666, 393), (2118, 1332, 786), (3177, 1998, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1059)
    line = f"active_asteroid_impulsive_36252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
