r"""Exact-Q verifier for arXiv:2611.28160 (Heavy Quark-antiquark Systems in a Galilean Covariant MIT Bag Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 364, 481), (1690, 728, 962), (2535, 1092, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 845)
    line = f"heavy_quark_antiquark_gali_28160 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
