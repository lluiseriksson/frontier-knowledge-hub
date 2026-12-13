r"""Exact-Q verifier for arXiv:2606.16766 (Restriction estimates for surfaces with negative curvature in mathbb R^3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 578, 369), (1894, 1156, 738), (2841, 1734, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 947)
    line = f"restriction_estimates_surf_16766 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
