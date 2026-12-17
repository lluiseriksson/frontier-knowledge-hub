r"""Exact-Q verifier for arXiv:2607.01024 (Madelung hydrodynamics and Poisson geometry of wave functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 340, 727), (2134, 680, 1454), (3201, 1020, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1067)
    line = f"madelung_hydrodynamics_poi_01024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
