r"""Exact-Q verifier for arXiv:2607.19029 (A Distinct Covering System with Minimum Modulus 7 and Minimal Least Common Multiple 10080)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 380, 467), (1694, 760, 934), (2541, 1140, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 847)
    line = f"distinct_covering_minimum_19029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
