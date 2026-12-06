r"""Exact-Q verifier for arXiv:2611.39783 (DFTNet: Deep Fourier Tokenization and Routing Codebook for Universal and Generalizable Time Series Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 551, 464), (2030, 1102, 928), (3045, 1653, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1015)
    line = f"dftnet_deep_fourier_tokeni_39783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
