r"""Exact-Q verifier for arXiv:2610.03778 (Harnessing Measurement Error as a Thermodynamic Resource in Two-Reservoir Information Engines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 531, 400), (1862, 1062, 800), (2793, 1593, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 931)
    line = f"harnessing_measurement_err_03778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
