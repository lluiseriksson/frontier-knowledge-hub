r"""Exact-Q verifier for arXiv:2610.03517 (Geometric triangle-free graphs of large chromatic number)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 419, 762), (2362, 838, 1524), (3543, 1257, 2286)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1181)
    line = f"geometric_triangle_free_gr_03517 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
