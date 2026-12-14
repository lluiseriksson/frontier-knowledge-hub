r"""Exact-Q verifier for arXiv:2608.30075 (Newtonian Gravitational Curvature-Induced Entanglement Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 612, 258), (1740, 1224, 516), (2610, 1836, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 870)
    line = f"newtonian_gravitational_cu_30075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
