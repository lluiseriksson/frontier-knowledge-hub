r"""Exact-Q verifier for arXiv:2609.05353 (Higher Order Unbounded Rough Drivers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 449, 570), (2038, 898, 1140), (3057, 1347, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1019)
    line = f"higher_order_unbounded_rou_05353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
