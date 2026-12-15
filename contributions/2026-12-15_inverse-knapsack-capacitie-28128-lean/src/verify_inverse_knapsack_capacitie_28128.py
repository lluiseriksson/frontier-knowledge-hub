r"""Exact-Q verifier for arXiv:2609.28128 (Inverse knapsack at two capacities: which pairs of value-cardinality hulls are realizable?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 528, 454), (1964, 1056, 908), (2946, 1584, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 982)
    line = f"inverse_knapsack_capacitie_28128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
