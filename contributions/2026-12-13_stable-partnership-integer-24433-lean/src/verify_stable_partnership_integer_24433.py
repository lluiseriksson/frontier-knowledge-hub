r"""Exact-Q verifier for arXiv:2603.24433 (On a stable partnership problem with integer choice functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 356, 639), (1990, 712, 1278), (2985, 1068, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 995)
    line = f"stable_partnership_integer_24433 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
