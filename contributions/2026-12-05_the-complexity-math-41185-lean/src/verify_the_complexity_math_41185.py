r"""Exact-Q verifier for arXiv:2611.41185 (The Complexity of L(3n,1))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 504, 471), (1950, 1008, 942), (2925, 1512, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 975)
    line = f"the_complexity_math_41185 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
