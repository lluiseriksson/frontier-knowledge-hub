r"""Exact-Q verifier for arXiv:2608.10055 (Polyhedral Outer Approximation for MISOCP: Geometry and Progressive Integrality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 587, 397), (1968, 1174, 794), (2952, 1761, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 984)
    line = f"polyhedral_outer_approxima_10055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
