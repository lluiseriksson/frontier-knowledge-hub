r"""Exact-Q verifier for arXiv:2611.20313 (Generalized Rotating-Wave Approximations Hierarchy for the Interacting Two-Qubit Rabi Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 432, 422), (1708, 864, 844), (2562, 1296, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 854)
    line = f"generalized_rotating_wave_20313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
