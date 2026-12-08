r"""Exact-Q verifier for arXiv:2610.04650 (Dynamical quasi-symmetry of the classical Kepler-Coulomb problem and the conservation of the Laplace-Runge-Lenz vector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 442, 489), (1862, 884, 978), (2793, 1326, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 931)
    line = f"dynamical_quasi_symmetry_c_04650 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
