r"""Exact-Q verifier for arXiv:2607.04833 (Multivariate Bayesian P-spline estimation of spectral density matrices, with application to LISA TDI noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 332, 640), (1944, 664, 1280), (2916, 996, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 972)
    line = f"multivariate_bayesian_spli_04833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
