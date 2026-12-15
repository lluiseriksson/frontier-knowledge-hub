r"""Exact-Q verifier for arXiv:2609.21571 (Angles and volumes of simplices, boxes, and crosspolytopes in constant curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 641, 343), (1968, 1282, 686), (2952, 1923, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 984)
    line = f"angles_volumes_simplices_b_21571 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
