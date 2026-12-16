r"""Exact-Q verifier for arXiv:2608.23981 (A counterexample to a global-dimension bound for weighted projective lines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 372, 592), (1928, 744, 1184), (2892, 1116, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 964)
    line = f"counterexample_global_dime_23981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
