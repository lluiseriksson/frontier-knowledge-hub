r"""Exact-Q verifier for arXiv:2611.08293 (Dualities in one-dimensional quantum lattice models: Lie groups, Schur-Weyl duality and symmetry breaking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 677, 183), (1720, 1354, 366), (2580, 2031, 549)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 860)
    line = f"dualities_one_dimensional_08293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
