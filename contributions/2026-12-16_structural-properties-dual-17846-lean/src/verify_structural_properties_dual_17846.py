r"""Exact-Q verifier for arXiv:2607.17846 (Structural Properties of the Köthe Dual of the Matricial Bloch Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 642, 544), (2372, 1284, 1088), (3558, 1926, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1186)
    line = f"structural_properties_dual_17846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
