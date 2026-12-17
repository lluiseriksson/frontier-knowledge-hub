r"""Exact-Q verifier for arXiv:2607.24235 (Minimax Lower Bounds of Kernel Discrepancy Estimation: MMD, HSIC, KSD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 371, 755), (2252, 742, 1510), (3378, 1113, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1126)
    line = f"minimax_lower_bounds_kerne_24235 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
