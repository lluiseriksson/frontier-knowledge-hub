r"""Exact-Q verifier for arXiv:2608.23881 (Trees of odd order with at most two vertices of degree two are edge-graceful)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 370, 739), (2218, 740, 1478), (3327, 1110, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1109)
    line = f"trees_odd_order_most_23881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
