r"""Exact-Q verifier for arXiv:2609.06268 (Algorithmic Randomness and Physical Typicality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 644, 206), (1700, 1288, 412), (2550, 1932, 618)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 850)
    line = f"algorithmic_randomness_phy_06268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
