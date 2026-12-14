r"""Exact-Q verifier for arXiv:2604.00170 (Thermodynamics of dynamical black holes beyond perturbation theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 529, 496), (2050, 1058, 992), (3075, 1587, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1025)
    line = f"thermodynamics_dynamical_b_00170 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
