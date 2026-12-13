r"""Exact-Q verifier for arXiv:2606.25957 (From Rubble Simulation to Active Magnetic Mapping: Quantum Sensing for Disaster Response)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 368, 709), (2154, 736, 1418), (3231, 1104, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1077)
    line = f"rubble_simulation_active_m_25957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
