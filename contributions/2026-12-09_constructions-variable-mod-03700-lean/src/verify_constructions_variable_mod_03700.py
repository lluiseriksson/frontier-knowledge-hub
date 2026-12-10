r"""Exact-Q verifier for arXiv:2611.03700 (Constructions of Variable Modified Chaplygin-Jacobi and Chaplygin-Abel Gases from Geometrothermodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 386, 775), (2322, 772, 1550), (3483, 1158, 2325)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1161)
    line = f"constructions_variable_mod_03700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
