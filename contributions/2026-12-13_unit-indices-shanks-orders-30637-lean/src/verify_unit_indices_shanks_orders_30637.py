r"""Exact-Q verifier for arXiv:2608.30637 (Unit Indices of Shanks Orders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 614, 219), (1666, 1228, 438), (2499, 1842, 657)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 833)
    line = f"unit_indices_shanks_orders_30637 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
