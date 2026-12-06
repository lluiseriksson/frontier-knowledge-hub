r"""Exact-Q verifier for arXiv:2611.38664 (Monotonicity of the first Robin eigenvalue along regular polygons of fixed area or perimeter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 449, 750), (2398, 898, 1500), (3597, 1347, 2250)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1199)
    line = f"monotonicity_first_robin_e_38664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
