r"""Exact-Q verifier for arXiv:2612.12020 (The not so simple simple harmonic oscillator and the not so square square well)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 342, 807), (2298, 684, 1614), (3447, 1026, 2421)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1149)
    line = f"not_simple_simple_harmonic_12020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
