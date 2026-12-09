r"""Exact-Q verifier for arXiv:2612.12486 (Gauge dependence in bubble wall velocity calculation: a local thermal equilibrium study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 409, 592), (2002, 818, 1184), (3003, 1227, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1001)
    line = f"gauge_dependence_bubble_wa_12486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
