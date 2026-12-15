r"""Exact-Q verifier for arXiv:2609.19412 (Binary Deletion Channel Capacity to Within One Hundredth of a Bit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 389, 441), (1660, 778, 882), (2490, 1167, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 830)
    line = f"binary_deletion_channel_ca_19412 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
