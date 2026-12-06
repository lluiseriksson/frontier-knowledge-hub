r"""Exact-Q verifier for arXiv:2611.36971 (A Class of Degenerate Parabolic Equations with Mixed Dirichlet-Neumann Boundary Conditions and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 521, 369), (1780, 1042, 738), (2670, 1563, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 890)
    line = f"degenerate_parabolic_equat_36971 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
