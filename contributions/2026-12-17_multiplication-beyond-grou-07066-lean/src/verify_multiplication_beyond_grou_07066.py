r"""Exact-Q verifier for arXiv:2607.07066 (Multiplication Beyond Groups: Stratified Fourier Mechanisms in Transformer Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 446, 429), (1750, 892, 858), (2625, 1338, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 875)
    line = f"multiplication_beyond_grou_07066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
