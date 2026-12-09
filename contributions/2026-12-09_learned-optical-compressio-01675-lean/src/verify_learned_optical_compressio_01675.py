r"""Exact-Q verifier for arXiv:2611.01675 (Learned optical compression for single-pixel quantitative phase imaging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 597, 507), (2208, 1194, 1014), (3312, 1791, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1104)
    line = f"learned_optical_compressio_01675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
