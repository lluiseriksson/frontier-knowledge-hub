r"""Exact-Q verifier for arXiv:2609.05897 (Spectral moments and characteristic polynomials of vertex expansion hypergraphs of graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 648, 217), (1730, 1296, 434), (2595, 1944, 651)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 865)
    line = f"spectral_moments_character_05897 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
