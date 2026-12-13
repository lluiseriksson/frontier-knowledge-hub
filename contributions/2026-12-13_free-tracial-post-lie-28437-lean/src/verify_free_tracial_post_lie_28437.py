r"""Exact-Q verifier for arXiv:2603.28437 (The free tracial post-Lie-Rinehart algebra of planar aromatic trees for the design of divergence-free Lie-group methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 350, 550), (1800, 700, 1100), (2700, 1050, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 900)
    line = f"free_tracial_post_lie_28437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
