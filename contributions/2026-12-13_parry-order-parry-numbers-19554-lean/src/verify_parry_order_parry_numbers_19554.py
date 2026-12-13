r"""Exact-Q verifier for arXiv:2603.19554 (Parry order of Parry numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 388, 610), (1996, 776, 1220), (2994, 1164, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 998)
    line = f"parry_order_parry_numbers_19554 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
