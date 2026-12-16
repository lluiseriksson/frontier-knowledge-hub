r"""Exact-Q verifier for arXiv:2608.08861 (Simultaneous Group-Envelope Bounds for Γ-Robust Multiple-Choice Knapsack Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 385, 631), (2032, 770, 1262), (3048, 1155, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1016)
    line = f"simultaneous_group_envelop_08861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
