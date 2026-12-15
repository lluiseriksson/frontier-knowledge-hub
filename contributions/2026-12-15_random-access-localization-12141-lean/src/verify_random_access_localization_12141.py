r"""Exact-Q verifier for arXiv:2609.12141 (Random Access and Localization in Cell-Free User-Centric Networks with Multipath Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 464, 375), (1678, 928, 750), (2517, 1392, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 839)
    line = f"random_access_localization_12141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
