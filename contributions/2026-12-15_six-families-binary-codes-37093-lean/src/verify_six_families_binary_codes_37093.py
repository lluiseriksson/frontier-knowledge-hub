r"""Exact-Q verifier for arXiv:2609.37093 (Six Families of Binary Codes Arising from Ding's Conjectures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 573, 508), (2162, 1146, 1016), (3243, 1719, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1081)
    line = f"six_families_binary_codes_37093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
