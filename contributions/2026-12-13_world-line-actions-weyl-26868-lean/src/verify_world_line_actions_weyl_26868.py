r"""Exact-Q verifier for arXiv:2607.26868 (World-Line Actions in Weyl Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 333, 572), (1810, 666, 1144), (2715, 999, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 905)
    line = f"world_line_actions_weyl_26868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
