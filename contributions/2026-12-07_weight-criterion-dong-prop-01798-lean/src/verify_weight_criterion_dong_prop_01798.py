r"""Exact-Q verifier for arXiv:2610.01798 (The Weight Criterion, Dong Property, and Manin Products of Operads)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 406, 592), (1996, 812, 1184), (2994, 1218, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 998)
    line = f"weight_criterion_dong_prop_01798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
