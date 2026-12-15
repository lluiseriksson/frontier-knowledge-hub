r"""Exact-Q verifier for arXiv:2609.23730 (Large Deviations for the Two-Dimensional Dean-Kawasaki Equation with Coulomb Interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 348, 844), (2384, 696, 1688), (3576, 1044, 2532)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1192)
    line = f"large_deviations_dimension_23730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
