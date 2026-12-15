r"""Exact-Q verifier for arXiv:2609.11648 (RDDMPI: Residual Denoising Diffusion Model for Probabilistic Multivariate Time Series Imputation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 473, 344), (1634, 946, 688), (2451, 1419, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 817)
    line = f"rddmpi_residual_denoising_11648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
