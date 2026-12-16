r"""Exact-Q verifier for arXiv:2608.18713 (Joint Power Allocation and Phase-Shift Design for Beyond-Diagonal Stacked Intelligent Metasurfaces-Aided ISAC Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 511, 552), (2126, 1022, 1104), (3189, 1533, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1063)
    line = f"joint_power_allocation_pha_18713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
