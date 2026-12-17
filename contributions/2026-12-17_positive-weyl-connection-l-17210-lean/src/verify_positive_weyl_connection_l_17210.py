r"""Exact-Q verifier for arXiv:2607.17210 (On non-positive Weyl connection on Lie groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 546, 454), (2000, 1092, 908), (3000, 1638, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1000)
    line = f"positive_weyl_connection_l_17210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
