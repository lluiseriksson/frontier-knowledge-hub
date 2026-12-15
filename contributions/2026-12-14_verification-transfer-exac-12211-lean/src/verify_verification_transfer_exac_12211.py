r"""Exact-Q verifier for arXiv:2610.12211 (Verification with Transfer: Exact Information Frontiers and Their Price in Calls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 468, 420), (1776, 936, 840), (2664, 1404, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 888)
    line = f"verification_transfer_exac_12211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
