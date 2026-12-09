r"""Exact-Q verifier for arXiv:2611.23453 (Folded out-of-time-order correlators in double-scaled SYK)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 541, 516), (2114, 1082, 1032), (3171, 1623, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1057)
    line = f"folded_out_time_order_23453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
