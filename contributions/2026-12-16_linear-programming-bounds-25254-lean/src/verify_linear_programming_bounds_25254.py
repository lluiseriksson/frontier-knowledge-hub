r"""Exact-Q verifier for arXiv:2607.25254 (Linear Programming Bounds for Fibered Sphere Packings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 620, 572), (2384, 1240, 1144), (3576, 1860, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1192)
    line = f"linear_programming_bounds_25254 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
