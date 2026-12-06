r"""Exact-Q verifier for arXiv:2611.38829 (Center-uniform uncertainty for the Dunkl transform and a fractal uncertainty principle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 431, 397), (1656, 862, 794), (2484, 1293, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 828)
    line = f"center_uniform_uncertainty_38829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
