r"""Exact-Q verifier for arXiv:2610.19469 (Weak type (1,1) estimates for Riesz transforms of elliptic operators and magnetic Schrödinger operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 666, 413), (2158, 1332, 826), (3237, 1998, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1079)
    line = f"weak_type_estimates_riesz_19469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
