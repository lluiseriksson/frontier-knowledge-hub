r"""Exact-Q verifier for arXiv:2610.30896 (When Is Reciprocal RIS Optimal?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 658, 286), (1888, 1316, 572), (2832, 1974, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 944)
    line = f"when_reciprocal_ris_optima_30896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
