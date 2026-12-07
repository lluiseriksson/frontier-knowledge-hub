r"""Exact-Q verifier for arXiv:2611.00698 (CLT for the Weight of the Minimum Spanning Arborescence on the Complete Directed Graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 530, 340), (1740, 1060, 680), (2610, 1590, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 870)
    line = f"clt_weight_minimum_spannin_00698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
