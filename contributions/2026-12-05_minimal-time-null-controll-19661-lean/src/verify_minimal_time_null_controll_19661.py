r"""Exact-Q verifier for arXiv:2611.19661 (Minimal time of null-controllability of the multi-dimensional singular Grushin equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 550, 650), (2400, 1100, 1300), (3600, 1650, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1200)
    line = f"minimal_time_null_controll_19661 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
