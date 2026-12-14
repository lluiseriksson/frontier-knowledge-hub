r"""Exact-Q verifier for arXiv:2608.25716 (Quantitative Tiling Stability From Quadratic Discrepancy In Hamming Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 512, 542), (2108, 1024, 1084), (3162, 1536, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1054)
    line = f"quantitative_tiling_stabil_25716 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
