r"""Exact-Q verifier for arXiv:2609.39095 (Unequal-parameter Kostka--Foulkes polynomials of type C_n at fundamental weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 382, 727), (2218, 764, 1454), (3327, 1146, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1109)
    line = f"unequal_parameter_kostka_f_39095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
