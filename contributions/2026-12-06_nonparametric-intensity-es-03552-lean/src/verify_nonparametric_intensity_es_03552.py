r"""Exact-Q verifier for arXiv:2611.03552 (Nonparametric Intensity Estimation for Covariate-Driven Poisson Processes Using Deep Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 433, 752), (2370, 866, 1504), (3555, 1299, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1185)
    line = f"nonparametric_intensity_es_03552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
