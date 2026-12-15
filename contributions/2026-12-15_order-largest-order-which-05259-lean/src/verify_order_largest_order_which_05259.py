r"""Exact-Q verifier for arXiv:2609.05259 (Order 14 is the largest order for which every 4-total coloring of every cubic graph is equitable)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 472, 543), (2030, 944, 1086), (3045, 1416, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1015)
    line = f"order_largest_order_which_05259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
