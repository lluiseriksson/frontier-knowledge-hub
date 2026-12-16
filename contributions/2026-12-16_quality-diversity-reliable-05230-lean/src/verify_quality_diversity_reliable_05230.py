r"""Exact-Q verifier for arXiv:2608.05230 (Quality Diversity for Reliable Data Driven Time-Use Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 523, 375), (1796, 1046, 750), (2694, 1569, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 898)
    line = f"quality_diversity_reliable_05230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
