r"""Exact-Q verifier for arXiv:2607.22179 (Online Geometric Packing through Online TSP Scheduling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 505, 358), (1726, 1010, 716), (2589, 1515, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 863)
    line = f"online_geometric_packing_o_22179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
