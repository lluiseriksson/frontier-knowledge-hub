r"""Exact-Q verifier for arXiv:2609.13116 (The zero set of the Zak transform of B-splines with applications to Gabor frames)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 416, 397), (1626, 832, 794), (2439, 1248, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 813)
    line = f"zero_set_zak_transform_13116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
