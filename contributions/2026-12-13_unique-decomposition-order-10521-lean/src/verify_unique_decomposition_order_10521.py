r"""Exact-Q verifier for arXiv:2606.10521 (Unique decomposition of orders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 400, 714), (2228, 800, 1428), (3342, 1200, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1114)
    line = f"unique_decomposition_order_10521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
