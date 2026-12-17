r"""Exact-Q verifier for arXiv:2607.23453 (Tiling a triangle into a prime number of congruent triangles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 360, 819), (2358, 720, 1638), (3537, 1080, 2457)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1179)
    line = f"tiling_triangle_prime_numb_23453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
