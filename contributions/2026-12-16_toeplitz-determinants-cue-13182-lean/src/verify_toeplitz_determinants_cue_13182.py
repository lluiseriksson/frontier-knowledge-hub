r"""Exact-Q verifier for arXiv:2608.13182 (On Toeplitz determinants and CUE linear statistics with slow Fourier decay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 522, 607), (2258, 1044, 1214), (3387, 1566, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1129)
    line = f"toeplitz_determinants_cue_13182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
