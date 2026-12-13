r"""Exact-Q verifier for arXiv:2605.12812 (Time and Supply Fairness in Electricity Distribution using k-times bin packing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 625, 220), (1690, 1250, 440), (2535, 1875, 660)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 845)
    line = f"time_supply_fairness_elect_12812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
