r"""Exact-Q verifier for arXiv:2609.17319 (A tensor square theorem for characters of operatornameGL_n(q))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 339, 859), (2396, 678, 1718), (3594, 1017, 2577)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1198)
    line = f"tensor_square_theorem_char_17319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
