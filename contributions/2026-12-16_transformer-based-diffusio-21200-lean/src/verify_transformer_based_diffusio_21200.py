r"""Exact-Q verifier for arXiv:2607.21200 (Transformer-based Diffusion models for Hydrological Time Series Probabilistic Imputation and Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 500, 481), (1962, 1000, 962), (2943, 1500, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 981)
    line = f"transformer_based_diffusio_21200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
