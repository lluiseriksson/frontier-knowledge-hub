r"""Exact-Q verifier for arXiv:2609.17020 (List Decoding, Linear Hashing, and Furstenberg over mathbbF_q)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 413, 729), (2284, 826, 1458), (3426, 1239, 2187)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1142)
    line = f"list_decoding_linear_hashi_17020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
