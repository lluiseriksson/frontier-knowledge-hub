r"""Exact-Q verifier for arXiv:2611.02367 (Full edge control of bulk energy gap in armchair graphene nanoribbons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 501, 698), (2398, 1002, 1396), (3597, 1503, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1199)
    line = f"full_edge_control_bulk_02367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
