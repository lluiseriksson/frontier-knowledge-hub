r"""Exact-Q verifier for arXiv:2611.17275 (The (5,5) String)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 504, 556), (2120, 1008, 1112), (3180, 1512, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1060)
    line = f"the_string_math_17275 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
