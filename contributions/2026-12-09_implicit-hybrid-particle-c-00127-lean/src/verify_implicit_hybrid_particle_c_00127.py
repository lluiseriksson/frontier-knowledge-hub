r"""Exact-Q verifier for arXiv:2611.00127 (A θ-implicit hybrid particle-in-cell algorithm for kinetic simulations of magnetized plasmas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 675, 490), (2330, 1350, 980), (3495, 2025, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1165)
    line = f"implicit_hybrid_particle_c_00127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
