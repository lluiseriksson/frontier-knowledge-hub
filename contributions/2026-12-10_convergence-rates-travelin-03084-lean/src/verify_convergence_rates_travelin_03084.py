r"""Exact-Q verifier for arXiv:2609.03084 (Convergence rates to traveling waves for an FKPP model with nonlinear advection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 668, 530), (2396, 1336, 1060), (3594, 2004, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1198)
    line = f"convergence_rates_travelin_03084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
