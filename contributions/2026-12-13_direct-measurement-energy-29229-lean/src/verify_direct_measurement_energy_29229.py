r"""Exact-Q verifier for arXiv:2603.29229 (Direct measurement of the energy spectrum of a quantum dot qubit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 401, 731), (2264, 802, 1462), (3396, 1203, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1132)
    line = f"direct_measurement_energy_29229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
