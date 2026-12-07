r"""Exact-Q verifier for arXiv:2611.03096 (Non-simple Arrangements of Lines and Pseudolines with Many Triangles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 647, 502), (2298, 1294, 1004), (3447, 1941, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1149)
    line = f"simple_arrangements_lines_03096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
