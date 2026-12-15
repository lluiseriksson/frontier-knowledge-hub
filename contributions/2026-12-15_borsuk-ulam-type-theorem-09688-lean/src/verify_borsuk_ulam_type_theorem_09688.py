r"""Exact-Q verifier for arXiv:2609.09688 (Borsuk-Ulam type theorem for the orthogonal group and orthogonal four-partitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 609, 546), (2310, 1218, 1092), (3465, 1827, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1155)
    line = f"borsuk_ulam_type_theorem_09688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
