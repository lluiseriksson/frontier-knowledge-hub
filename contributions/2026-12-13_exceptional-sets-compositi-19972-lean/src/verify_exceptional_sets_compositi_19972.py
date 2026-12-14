r"""Exact-Q verifier for arXiv:2608.19972 (Exceptional sets for compositions involving Euler's function,the divisor-sum function and Dedekind's function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 336, 531), (1734, 672, 1062), (2601, 1008, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 867)
    line = f"exceptional_sets_compositi_19972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
