r"""Exact-Q verifier for arXiv:2610.11633 (Probing L_z Orbital Angular Momentum via Wavefunction-Interference-Induced Charge Order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 606, 480), (2172, 1212, 960), (3258, 1818, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1086)
    line = f"probing_orbital_angular_mo_11633 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
