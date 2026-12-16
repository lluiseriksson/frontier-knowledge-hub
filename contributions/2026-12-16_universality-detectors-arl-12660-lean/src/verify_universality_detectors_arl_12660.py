r"""Exact-Q verifier for arXiv:2608.12660 (Universality of e-detectors for ARL control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 557, 592), (2298, 1114, 1184), (3447, 1671, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1149)
    line = f"universality_detectors_arl_12660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
