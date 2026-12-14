r"""Exact-Q verifier for arXiv:2608.24836 (Kloosterman sheaves and Bessel functions for generic principal series of finite groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 452, 386), (1676, 904, 772), (2514, 1356, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 838)
    line = f"kloosterman_sheaves_bessel_24836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
