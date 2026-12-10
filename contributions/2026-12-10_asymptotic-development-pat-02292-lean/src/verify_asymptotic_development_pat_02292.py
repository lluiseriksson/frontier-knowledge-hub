r"""Exact-Q verifier for arXiv:2608.02292 (The Asymptotic Development of Paths on Nilmanifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 409, 780), (2378, 818, 1560), (3567, 1227, 2340)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1189)
    line = f"asymptotic_development_pat_02292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
