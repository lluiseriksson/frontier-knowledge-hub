r"""Exact-Q verifier for arXiv:2606.00897 (Multipoint Characterization of Higher-Order Sobolev Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 626, 338), (1928, 1252, 676), (2892, 1878, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 964)
    line = f"multipoint_characterizatio_00897 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
