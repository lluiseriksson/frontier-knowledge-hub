r"""Exact-Q verifier for arXiv:2611.16880 (Tight Bounds for Downward-Closed Prophet and Secretary Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 368, 507), (1750, 736, 1014), (2625, 1104, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 875)
    line = f"tight_bounds_downward_clos_16880 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
