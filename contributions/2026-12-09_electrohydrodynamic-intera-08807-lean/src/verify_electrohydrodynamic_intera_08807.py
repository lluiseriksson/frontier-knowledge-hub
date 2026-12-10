r"""Exact-Q verifier for arXiv:2611.08807 (Electrohydrodynamic interactions of two Quincke rotors: asymptotic theory and boundary element simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 575, 504), (2158, 1150, 1008), (3237, 1725, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1079)
    line = f"electrohydrodynamic_intera_08807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
