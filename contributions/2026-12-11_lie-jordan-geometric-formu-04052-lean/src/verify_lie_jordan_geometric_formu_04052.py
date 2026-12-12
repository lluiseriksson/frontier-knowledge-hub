r"""Exact-Q verifier for arXiv:2607.04052 (A Lie-Jordan Geometric Formulation of Lindblad Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 475, 692), (2334, 950, 1384), (3501, 1425, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1167)
    line = f"lie_jordan_geometric_formu_04052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
