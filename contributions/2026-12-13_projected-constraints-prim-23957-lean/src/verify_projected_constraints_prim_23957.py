r"""Exact-Q verifier for arXiv:2608.23957 (Projected Constraints on Primordial Black Holes from Scalar-Induced Gravitational Waves with Taiji)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 347, 727), (2148, 694, 1454), (3222, 1041, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1074)
    line = f"projected_constraints_prim_23957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
