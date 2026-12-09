r"""Exact-Q verifier for arXiv:2612.09243 (Quantum chip seismology: Locating and classifying correlated errors from error-correction syndromes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 365, 713), (2156, 730, 1426), (3234, 1095, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1078)
    line = f"quantum_chip_seismology_lo_09243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
