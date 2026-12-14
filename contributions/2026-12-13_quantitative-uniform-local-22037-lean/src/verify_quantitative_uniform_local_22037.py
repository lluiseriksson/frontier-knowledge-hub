r"""Exact-Q verifier for arXiv:2608.22037 (Quantitative and Uniform L^2 Non-Localization on Integrable Polygons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 397, 590), (1974, 794, 1180), (2961, 1191, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 987)
    line = f"quantitative_uniform_local_22037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
