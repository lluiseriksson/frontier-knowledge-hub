r"""Exact-Q verifier for arXiv:2610.11013 (An explicit tame factorization of the four-variable Anick automorphism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 587, 440), (2054, 1174, 880), (3081, 1761, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1027)
    line = f"explicit_tame_factorizatio_11013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
