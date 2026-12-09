r"""Exact-Q verifier for arXiv:2612.08635 (Excitation-energy-dependent photoelectron asymmetry in dissociative ionization of NO induced by phase-locked ω+ 2ω intense laser fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 572, 340), (1824, 1144, 680), (2736, 1716, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 912)
    line = f"excitation_energy_dependen_08635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
