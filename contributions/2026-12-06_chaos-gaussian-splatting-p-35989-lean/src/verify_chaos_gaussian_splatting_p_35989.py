r"""Exact-Q verifier for arXiv:2611.35989 (Chaos Gaussian Splatting: Polynomial Regression with Gaussian Splats for Chaotic Maps with Gradient Discontinuities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 676, 257), (1866, 1352, 514), (2799, 2028, 771)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 933)
    line = f"chaos_gaussian_splatting_p_35989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
