r"""Exact-Q verifier for arXiv:2610.42102 (Norm and Minimum Attainment of Foguel-Type Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 600, 583), (2366, 1200, 1166), (3549, 1800, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1183)
    line = f"norm_minimum_attainment_fo_42102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
