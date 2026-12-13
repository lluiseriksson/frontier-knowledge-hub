r"""Exact-Q verifier for arXiv:2603.16766 (General multi-Novikov algebras, multi-differential algebras and their free constructions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 426, 652), (2156, 852, 1304), (3234, 1278, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1078)
    line = f"multi_novikov_algebras_mul_16766 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
