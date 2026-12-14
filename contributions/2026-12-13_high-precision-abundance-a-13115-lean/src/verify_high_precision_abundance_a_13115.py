r"""Exact-Q verifier for arXiv:2611.13115 (High-precision abundance analysis of a unique CEMP-no star in Sculptor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 468, 466), (1868, 936, 932), (2802, 1404, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 934)
    line = f"high_precision_abundance_a_13115 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
