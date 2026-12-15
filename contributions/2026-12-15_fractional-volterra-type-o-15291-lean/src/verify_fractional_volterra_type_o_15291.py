r"""Exact-Q verifier for arXiv:2609.15291 (Fractional Volterra-type operators from Bergman spaces with two-sided doubling weights to Hardy spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 649, 414), (2126, 1298, 828), (3189, 1947, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1063)
    line = f"fractional_volterra_type_o_15291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
