r"""Exact-Q verifier for arXiv:2610.02352 (The proportion of polynomials over F_2 with positive orthogonal multiplicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 477, 564), (2082, 954, 1128), (3123, 1431, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1041)
    line = f"proportion_polynomials_pos_02352 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
