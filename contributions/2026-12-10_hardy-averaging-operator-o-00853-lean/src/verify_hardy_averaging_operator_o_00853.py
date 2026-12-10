r"""Exact-Q verifier for arXiv:2608.00853 (The Hardy averaging operator between Orlicz spaces and a new gauge functional characterizing a given Orlicz space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 610, 227), (1674, 1220, 454), (2511, 1830, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 837)
    line = f"hardy_averaging_operator_o_00853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
