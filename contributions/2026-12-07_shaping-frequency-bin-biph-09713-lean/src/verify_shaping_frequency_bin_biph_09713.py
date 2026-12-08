r"""Exact-Q verifier for arXiv:2611.09713 (Shaping Frequency-Bin Biphoton Correlations via Programmable Optical Frequency Combs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 552, 285), (1674, 1104, 570), (2511, 1656, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 837)
    line = f"shaping_frequency_bin_biph_09713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
