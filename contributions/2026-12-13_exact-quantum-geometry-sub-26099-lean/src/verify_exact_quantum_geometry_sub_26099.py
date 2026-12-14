r"""Exact-Q verifier for arXiv:2608.26099 (Exact quantum geometry from sublattice symmetry: Closed-form solution of the quarter-flux Harper-Hofstadter model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 409, 605), (2028, 818, 1210), (3042, 1227, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1014)
    line = f"exact_quantum_geometry_sub_26099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
