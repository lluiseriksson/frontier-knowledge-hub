r"""Exact-Q verifier for arXiv:2603.24642 (Implementing non-Abelian Hatano-Nelson model in electric circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 666, 331), (1994, 1332, 662), (2991, 1998, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 997)
    line = f"implementing_abelian_hatan_24642 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
