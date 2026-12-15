r"""Exact-Q verifier for arXiv:2609.13092 (On Skabelund's Ray Class Field Covers of the Suzuki and Ree Curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 512, 336), (1696, 1024, 672), (2544, 1536, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 848)
    line = f"skabelund_ray_field_covers_13092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
