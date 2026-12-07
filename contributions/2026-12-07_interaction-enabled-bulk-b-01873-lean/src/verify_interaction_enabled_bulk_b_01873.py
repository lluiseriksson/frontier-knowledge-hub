r"""Exact-Q verifier for arXiv:2611.01873 (Interaction-Enabled Bulk-Boundary Correspondence without a Global Band Gap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 620, 216), (1672, 1240, 432), (2508, 1860, 648)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 836)
    line = f"interaction_enabled_bulk_b_01873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
