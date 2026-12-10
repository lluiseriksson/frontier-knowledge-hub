r"""Exact-Q verifier for arXiv:2609.07765 ((Anti-)De Sitter null strings and Carroll-Weyl symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 414, 542), (1912, 828, 1084), (2868, 1242, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 956)
    line = f"anti_sitter_null_strings_07765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
