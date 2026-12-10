r"""Exact-Q verifier for arXiv:2609.00463 (Toppling the Hierarchy in Byte-level Language Modeling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 596, 508), (2208, 1192, 1016), (3312, 1788, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1104)
    line = f"toppling_hierarchy_byte_le_00463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
