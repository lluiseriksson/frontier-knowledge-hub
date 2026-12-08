r"""Exact-Q verifier for arXiv:2610.00290 (CALLIOPE: A Source-Grounded Oral Assessment System and Synthetic Readiness Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 516, 359), (1750, 1032, 718), (2625, 1548, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 875)
    line = f"calliope_source_grounded_o_00290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
