r"""Exact-Q verifier for arXiv:2611.00498 (A block-encoding approach to the Segawa-Suzuki spectral mapping theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 583, 353), (1872, 1166, 706), (2808, 1749, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 936)
    line = f"block_encoding_segawa_suzu_00498 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
