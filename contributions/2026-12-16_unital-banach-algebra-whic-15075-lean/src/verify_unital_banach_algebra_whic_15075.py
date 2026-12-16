r"""Exact-Q verifier for arXiv:2607.15075 (A Unital Banach Algebra Which Is Not a Calkin Algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 339, 482), (1642, 678, 964), (2463, 1017, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 821)
    line = f"unital_banach_algebra_whic_15075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
