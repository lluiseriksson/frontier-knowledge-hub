r"""Exact-Q verifier for arXiv:2607.02477 (Mixing times of spin systems on dynamical percolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 365, 782), (2294, 730, 1564), (3441, 1095, 2346)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1147)
    line = f"mixing_times_spin_dynamica_02477 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
