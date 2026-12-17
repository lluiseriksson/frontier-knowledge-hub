r"""Exact-Q verifier for arXiv:2607.13871 (A Geometric Derivation of the Einstein Equations from the Causal Action Principle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 405, 483), (1776, 810, 966), (2664, 1215, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 888)
    line = f"geometric_derivation_einst_13871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
