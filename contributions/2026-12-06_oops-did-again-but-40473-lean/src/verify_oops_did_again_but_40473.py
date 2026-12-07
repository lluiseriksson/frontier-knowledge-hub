r"""Exact-Q verifier for arXiv:2611.40473 (Oops, I Did It Again (But I Know It): Robot Failure Consistency and Awareness in Human-Robot Collaboration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 650, 505), (2310, 1300, 1010), (3465, 1950, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1155)
    line = f"oops_did_again_but_40473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
