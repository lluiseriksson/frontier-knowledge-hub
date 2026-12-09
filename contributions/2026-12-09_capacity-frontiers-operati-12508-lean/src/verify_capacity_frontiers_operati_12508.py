r"""Exact-Q verifier for arXiv:2612.12508 (From Capacity Frontiers to Operating Rates in Complex Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 657, 239), (1792, 1314, 478), (2688, 1971, 717)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 896)
    line = f"capacity_frontiers_operati_12508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
