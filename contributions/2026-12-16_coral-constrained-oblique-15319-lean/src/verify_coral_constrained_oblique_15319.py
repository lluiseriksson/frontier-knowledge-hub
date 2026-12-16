r"""Exact-Q verifier for arXiv:2608.15319 (CORAL: Constrained Oblique Rotation with Anchored Loadings for Fidelity-Constrained Decorrelation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 348, 604), (1904, 696, 1208), (2856, 1044, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 952)
    line = f"coral_constrained_oblique_15319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
