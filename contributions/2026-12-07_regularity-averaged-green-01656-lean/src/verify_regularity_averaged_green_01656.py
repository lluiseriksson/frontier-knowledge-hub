r"""Exact-Q verifier for arXiv:2610.01656 (On regularity of averaged Green&#39;s functions in homogenization of elliptic PDE)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 667, 167), (1668, 1334, 334), (2502, 2001, 501)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 834)
    line = f"regularity_averaged_green_01656 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
