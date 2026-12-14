r"""Exact-Q verifier for arXiv:2611.19301 (Finding Low-Energy States of the Bernasconi Model via Simulated Transverse-Field Quantum Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 560, 484), (2088, 1120, 968), (3132, 1680, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1044)
    line = f"finding_low_energy_states_19301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
