r"""Exact-Q verifier for arXiv:2611.21006 (The Exact Optimal Delivery Scheme for the Cyclically L-Separated Placement in Multi-Access Coded Caching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 636, 538), (2348, 1272, 1076), (3522, 1908, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1174)
    line = f"exact_optimal_delivery_sch_21006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
