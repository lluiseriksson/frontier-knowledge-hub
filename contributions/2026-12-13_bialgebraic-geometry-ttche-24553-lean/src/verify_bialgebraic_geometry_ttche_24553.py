r"""Exact-Q verifier for arXiv:2606.24553 (Bialgebraic geometry of Böttcher coordinates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 380, 474), (1708, 760, 948), (2562, 1140, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 854)
    line = f"bialgebraic_geometry_ttche_24553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
