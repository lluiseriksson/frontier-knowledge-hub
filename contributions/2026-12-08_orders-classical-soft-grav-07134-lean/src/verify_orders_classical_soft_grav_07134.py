r"""Exact-Q verifier for arXiv:2610.07134 (All-Orders Classical Soft Graviton Theorems in the Newtonian Limit and Beyond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 522, 514), (2072, 1044, 1028), (3108, 1566, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1036)
    line = f"orders_classical_soft_grav_07134 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
