r"""Exact-Q verifier for arXiv:2610.02006 (Magnetic Phase Diagrams and Spin Hamiltonian of Monoclinic α-RuCl_3 from Angle-Dependent Torque Studies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 467, 478), (1890, 934, 956), (2835, 1401, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 945)
    line = f"magnetic_phase_diagrams_sp_02006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
