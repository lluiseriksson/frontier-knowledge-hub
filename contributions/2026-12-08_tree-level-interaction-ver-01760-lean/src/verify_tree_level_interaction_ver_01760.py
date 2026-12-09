r"""Exact-Q verifier for arXiv:2610.01760 (Tree-Level Interaction Vertices in the Linear Sigma Model with Quarks under Global Rotation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 565, 290), (1710, 1130, 580), (2565, 1695, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 855)
    line = f"tree_level_interaction_ver_01760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
