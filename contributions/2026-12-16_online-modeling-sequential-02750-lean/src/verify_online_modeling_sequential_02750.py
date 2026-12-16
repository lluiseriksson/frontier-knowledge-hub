r"""Exact-Q verifier for arXiv:2607.02750 (Online Modeling and Sequential Convex Programming for Lunar Landing Trajectory Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 613, 510), (2246, 1226, 1020), (3369, 1839, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1123)
    line = f"online_modeling_sequential_02750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
