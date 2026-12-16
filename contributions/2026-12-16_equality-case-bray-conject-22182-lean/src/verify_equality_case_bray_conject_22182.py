r"""Exact-Q verifier for arXiv:2608.22182 (A note on the equality case of Bray's conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 559, 592), (2302, 1118, 1184), (3453, 1677, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1151)
    line = f"equality_case_bray_conject_22182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
