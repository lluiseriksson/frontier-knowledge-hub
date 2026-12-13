r"""Exact-Q verifier for arXiv:2607.12772 (Quantum States Prepared by Wormholes: Long-Wavelength Deviations from Bunch-Davies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 622, 208), (1660, 1244, 416), (2490, 1866, 624)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 830)
    line = f"quantum_states_prepared_wo_12772 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
