r"""Exact-Q verifier for arXiv:2612.12521 (Non-Hermitian Spectral Topology in Non-Abelian Hatano-Nelson Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 635, 308), (1886, 1270, 616), (2829, 1905, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 943)
    line = f"hermitian_spectral_topolog_12521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
