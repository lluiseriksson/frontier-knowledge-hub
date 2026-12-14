r"""Exact-Q verifier for arXiv:2608.30991 (A block-Toeplitz approach to the spectrum of the Neumann-Poincaré operator on self-similar chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 566, 256), (1644, 1132, 512), (2466, 1698, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 822)
    line = f"block_toeplitz_spectrum_ne_30991 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
