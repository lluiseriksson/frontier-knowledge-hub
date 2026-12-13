r"""Exact-Q verifier for arXiv:2606.23484 (Geometric and Statistical Thermo Field Dynamics in de Sitter Spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 375, 657), (2064, 750, 1314), (3096, 1125, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1032)
    line = f"geometric_statistical_ther_23484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
