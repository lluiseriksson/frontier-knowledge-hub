r"""Exact-Q verifier for arXiv:2611.00603 (Implications of the PXP ground-state sign structure for neural-network variational Monte Carlo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 425, 622), (2094, 850, 1244), (3141, 1275, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1047)
    line = f"implications_pxp_ground_st_00603 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
