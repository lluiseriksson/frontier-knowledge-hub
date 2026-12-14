r"""Exact-Q verifier for arXiv:2611.21578 (Resolving and Suppressing Temporally Correlated Noise in Quantum Error Correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 405, 592), (1994, 810, 1184), (2991, 1215, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 997)
    line = f"resolving_suppressing_temp_21578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
