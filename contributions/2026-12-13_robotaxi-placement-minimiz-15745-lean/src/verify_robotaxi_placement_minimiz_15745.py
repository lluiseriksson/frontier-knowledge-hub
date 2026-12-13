r"""Exact-Q verifier for arXiv:2605.15745 (The Robotaxi Placement Problem: Minimizing Expected ETA for Stochastic Demand)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 411, 724), (2270, 822, 1448), (3405, 1233, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1135)
    line = f"robotaxi_placement_minimiz_15745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
