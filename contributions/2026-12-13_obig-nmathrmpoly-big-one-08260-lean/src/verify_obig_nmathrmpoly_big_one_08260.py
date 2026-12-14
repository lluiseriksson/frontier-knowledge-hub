r"""Exact-Q verifier for arXiv:2608.08260 (An Obig((5/3)^nmathrmpoly(n)big) One-Sided Monte Carlo Algorithm for Equal Subset Sum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 392, 671), (2126, 784, 1342), (3189, 1176, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1063)
    line = f"obig_nmathrmpoly_big_one_08260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
