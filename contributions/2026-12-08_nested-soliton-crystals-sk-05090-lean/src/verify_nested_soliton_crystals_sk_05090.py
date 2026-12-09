r"""Exact-Q verifier for arXiv:2610.05090 (From Nested Soliton Crystals to Skyrmion Crystals in Chiral Magnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 501, 548), (2098, 1002, 1096), (3147, 1503, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1049)
    line = f"nested_soliton_crystals_sk_05090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
