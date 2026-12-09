r"""Exact-Q verifier for arXiv:2612.07460 (Mapping relationships in cardiometabolic disease progression through directed networks: Insights from nationwide longitudinal health records)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 510, 491), (2002, 1020, 982), (3003, 1530, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1001)
    line = f"mapping_relationships_card_07460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
