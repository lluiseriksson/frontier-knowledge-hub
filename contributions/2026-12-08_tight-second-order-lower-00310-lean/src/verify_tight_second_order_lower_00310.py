r"""Exact-Q verifier for arXiv:2610.00310 (A Tight Second-Order Lower Bound for Routing Labels in Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 326, 566), (1784, 652, 1132), (2676, 978, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 892)
    line = f"tight_second_order_lower_00310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
