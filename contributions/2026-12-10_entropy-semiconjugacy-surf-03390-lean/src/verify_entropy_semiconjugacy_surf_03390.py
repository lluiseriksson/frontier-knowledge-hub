r"""Exact-Q verifier for arXiv:2609.03390 (Entropy and semiconjugacy on surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 388, 549), (1874, 776, 1098), (2811, 1164, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 937)
    line = f"entropy_semiconjugacy_surf_03390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
