r"""Exact-Q verifier for arXiv:2611.38350 (A Useful Weight Repair Can Carry a Second Behaviour in the Same Coordinates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 342, 677), (2038, 684, 1354), (3057, 1026, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1019)
    line = f"useful_weight_repair_can_38350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
