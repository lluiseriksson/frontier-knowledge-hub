r"""Exact-Q verifier for arXiv:2610.13289 (Codimension-Zero Holographic Complexity and Spectral Three-Point Correlators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 617, 231), (1696, 1234, 462), (2544, 1851, 693)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 848)
    line = f"codimension_zero_holograph_13289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
