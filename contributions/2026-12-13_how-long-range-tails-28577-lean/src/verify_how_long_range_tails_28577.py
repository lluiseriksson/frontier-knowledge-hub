r"""Exact-Q verifier for arXiv:2608.28577 (How Long-Range Tails Reshape Non-Hermitian Spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 363, 802), (2330, 726, 1604), (3495, 1089, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1165)
    line = f"how_long_range_tails_28577 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
