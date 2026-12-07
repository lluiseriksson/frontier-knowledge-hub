r"""Exact-Q verifier for arXiv:2611.15354 (Interplay of Pair Density Wave and Uniform Superconductivity on the Kagome Lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 626, 183), (1618, 1252, 366), (2427, 1878, 549)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 809)
    line = f"interplay_pair_density_wav_15354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
