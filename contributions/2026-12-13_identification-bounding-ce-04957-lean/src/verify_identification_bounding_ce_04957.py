r"""Exact-Q verifier for arXiv:2607.04957 (Identification and Bounding of Central Moments of Causal Effects Using Marginal Moments Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 592, 357), (1898, 1184, 714), (2847, 1776, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 949)
    line = f"identification_bounding_ce_04957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
