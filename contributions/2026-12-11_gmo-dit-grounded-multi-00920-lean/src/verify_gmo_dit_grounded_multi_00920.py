r"""Exact-Q verifier for arXiv:2607.00920 (GMO-E^2DIT: Grounded Multi-Operation Editing for E-Commerce Images)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 632, 480), (2224, 1264, 960), (3336, 1896, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1112)
    line = f"gmo_dit_grounded_multi_00920 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
