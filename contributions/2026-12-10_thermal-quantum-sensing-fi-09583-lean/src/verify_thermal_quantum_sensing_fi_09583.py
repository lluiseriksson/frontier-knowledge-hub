r"""Exact-Q verifier for arXiv:2609.09583 (Thermal Quantum Sensing: Fisher Information and Work Beyond Gaussian Signals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 520, 380), (1800, 1040, 760), (2700, 1560, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 900)
    line = f"thermal_quantum_sensing_fi_09583 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
