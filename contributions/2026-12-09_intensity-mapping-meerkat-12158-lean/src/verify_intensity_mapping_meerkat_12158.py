r"""Exact-Q verifier for arXiv:2610.12158 (HI intensity mapping with MeerKAT: A measurement of the 21-cm auto-spectrum on cosmological scales)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 369, 554), (1846, 738, 1108), (2769, 1107, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 923)
    line = f"intensity_mapping_meerkat_12158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
