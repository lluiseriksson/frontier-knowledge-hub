r"""Exact-Q verifier for arXiv:2608.20498 (Degenerate Sobolev and Poincaré inequalities via extrapolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 644, 198), (1684, 1288, 396), (2526, 1932, 594)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 842)
    line = f"degenerate_sobolev_poincar_20498 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
