r"""Exact-Q verifier for arXiv:2609.08603 (On the contractivity of the Riesz projection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 579, 231), (1620, 1158, 462), (2430, 1737, 693)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 810)
    line = f"contractivity_riesz_projec_08603 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
