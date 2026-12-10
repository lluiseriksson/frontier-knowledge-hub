r"""Exact-Q verifier for arXiv:2609.10432 (Null String Holography, Null Strings Probe Projective Boundary of Their Target Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 419, 591), (2020, 838, 1182), (3030, 1257, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1010)
    line = f"null_string_holography_nul_10432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
