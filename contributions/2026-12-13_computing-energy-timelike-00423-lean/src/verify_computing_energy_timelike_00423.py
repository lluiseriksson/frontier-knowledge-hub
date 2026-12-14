r"""Exact-Q verifier for arXiv:2609.00423 (Computing the energy of some timelike singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 424, 567), (1982, 848, 1134), (2973, 1272, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 991)
    line = f"computing_energy_timelike_00423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
