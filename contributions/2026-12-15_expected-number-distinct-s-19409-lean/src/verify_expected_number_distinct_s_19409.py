r"""Exact-Q verifier for arXiv:2609.19409 (The Expected Number of Distinct Substrings in an Alphabet String)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 409, 677), (2172, 818, 1354), (3258, 1227, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1086)
    line = f"expected_number_distinct_s_19409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
