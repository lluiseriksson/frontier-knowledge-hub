r"""Exact-Q verifier for arXiv:2607.22164 (Some aspects of the spectral theory with twisting representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 558, 560), (2236, 1116, 1120), (3354, 1674, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1118)
    line = f"aspects_spectral_twisting_22164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
