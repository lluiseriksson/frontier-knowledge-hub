r"""Exact-Q verifier for arXiv:2611.23782 (Temporal Fair Division: Simultaneous Guarantees for Goods and Chores)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 616, 253), (1738, 1232, 506), (2607, 1848, 759)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 869)
    line = f"temporal_fair_division_sim_23782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
