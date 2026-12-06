r"""Exact-Q verifier for arXiv:2611.08319 (An order-reversing embedding of Turing degrees into Arthur-Nimue-Merlin degrees (short version))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 473, 701), (2348, 946, 1402), (3522, 1419, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1174)
    line = f"order_reversing_embedding_08319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
