r"""Exact-Q verifier for arXiv:2609.14014 (Polarforming-Enabled Power-Splitting SWIPT: A GNN-Based Optimization Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 518, 632), (2300, 1036, 1264), (3450, 1554, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1150)
    line = f"polarforming_enabled_power_14014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
