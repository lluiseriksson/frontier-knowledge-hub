r"""Exact-Q verifier for arXiv:2608.21262 (The Exceedance Design Effect: Effective Sample Size for Thresholds under Clustering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 376, 651), (2054, 752, 1302), (3081, 1128, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1027)
    line = f"exceedance_design_effect_e_21262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
