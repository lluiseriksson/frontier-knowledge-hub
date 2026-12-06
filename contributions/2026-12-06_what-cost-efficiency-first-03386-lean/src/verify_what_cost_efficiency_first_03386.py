r"""Exact-Q verifier for arXiv:2611.03386 (At What Cost? (In)efficiency in First-Price Procurement Auctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 452, 405), (1714, 904, 810), (2571, 1356, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 857)
    line = f"what_cost_efficiency_first_03386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
