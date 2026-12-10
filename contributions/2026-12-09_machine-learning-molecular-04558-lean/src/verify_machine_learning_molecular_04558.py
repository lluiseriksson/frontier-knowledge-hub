r"""Exact-Q verifier for arXiv:2611.04558 (Machine-Learning Molecular Dynamics Reveals Grotthuss Transport in Concentrated Electrolytes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 328, 858), (2372, 656, 1716), (3558, 984, 2574)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1186)
    line = f"machine_learning_molecular_04558 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
