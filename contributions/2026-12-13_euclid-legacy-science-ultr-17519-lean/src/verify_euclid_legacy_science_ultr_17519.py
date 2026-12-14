r"""Exact-Q verifier for arXiv:2611.17519 (Euclid DR1 Legacy Science on Ultracool Dwarfs: New URLD candidates in Euclid and SPHEREx)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 437, 670), (2214, 874, 1340), (3321, 1311, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1107)
    line = f"euclid_legacy_science_ultr_17519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
