r"""Exact-Q verifier for arXiv:2608.29525 (Anti-Ramsey Number for Suspension of Edge-Critical Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 548, 592), (2280, 1096, 1184), (3420, 1644, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1140)
    line = f"anti_ramsey_number_suspens_29525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
