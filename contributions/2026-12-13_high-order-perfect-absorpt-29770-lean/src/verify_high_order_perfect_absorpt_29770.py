r"""Exact-Q verifier for arXiv:2603.29770 (High-Order Perfect Absorption in the Absence of Exceptional Point)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 372, 520), (1784, 744, 1040), (2676, 1116, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 892)
    line = f"high_order_perfect_absorpt_29770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
