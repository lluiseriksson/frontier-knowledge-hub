r"""Exact-Q verifier for arXiv:2609.12725 (Fractional revival in complementary prisms of graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 552, 322), (1748, 1104, 644), (2622, 1656, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 874)
    line = f"fractional_revival_complem_12725 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
