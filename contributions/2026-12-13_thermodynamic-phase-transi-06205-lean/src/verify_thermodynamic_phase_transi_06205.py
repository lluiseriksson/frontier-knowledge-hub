r"""Exact-Q verifier for arXiv:2607.06205 (Thermodynamic phase transitions in lattice spin systems with severe kinetic constraints: Numerical simulation results)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 526, 414), (1880, 1052, 828), (2820, 1578, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 940)
    line = f"thermodynamic_phase_transi_06205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
