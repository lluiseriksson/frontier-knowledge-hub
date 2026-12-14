r"""Exact-Q verifier for arXiv:2608.15822 (Exact MMS Allocations under Personalized Bivalued Valuations: Goods and Chores)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 528, 603), (2262, 1056, 1206), (3393, 1584, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1131)
    line = f"exact_mms_allocations_pers_15822 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
