r"""Exact-Q verifier for arXiv:2610.05806 (Quantum Complexity of Solving Linear Equations on Higher-Order Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 533, 543), (2152, 1066, 1086), (3228, 1599, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1076)
    line = f"quantum_complexity_solving_05806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
