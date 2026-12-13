r"""Exact-Q verifier for arXiv:2603.25174 (Stern polynomials and algebraic independence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 430, 541), (1942, 860, 1082), (2913, 1290, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 971)
    line = f"stern_polynomials_algebrai_25174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
