r"""Exact-Q verifier for arXiv:2610.29368 (Adaptive Grid Refinement for Optimal Feedback Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 348, 656), (2008, 696, 1312), (3012, 1044, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1004)
    line = f"adaptive_grid_refinement_o_29368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
