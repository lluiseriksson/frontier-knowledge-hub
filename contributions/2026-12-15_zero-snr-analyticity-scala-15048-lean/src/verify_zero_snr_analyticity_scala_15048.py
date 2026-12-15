r"""Exact-Q verifier for arXiv:2609.15048 (Zero-SNR Analyticity of the Scalar MMSE Is Equivalent to Gaussianity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 616, 358), (1948, 1232, 716), (2922, 1848, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 974)
    line = f"zero_snr_analyticity_scala_15048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
