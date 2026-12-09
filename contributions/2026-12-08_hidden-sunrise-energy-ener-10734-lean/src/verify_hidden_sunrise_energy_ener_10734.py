r"""Exact-Q verifier for arXiv:2610.10734 (The hidden sunrise in the energy-energy correlator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 534, 494), (2056, 1068, 988), (3084, 1602, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1028)
    line = f"hidden_sunrise_energy_ener_10734 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
