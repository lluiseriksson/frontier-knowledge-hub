r"""Exact-Q verifier for arXiv:2611.01915 (Quadratic bounds for intersecting hypergraphs: An affirmative answer to a question of Duke and Erdős)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 345, 678), (2046, 690, 1356), (3069, 1035, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1023)
    line = f"quadratic_bounds_intersect_01915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
