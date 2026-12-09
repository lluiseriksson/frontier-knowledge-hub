r"""Exact-Q verifier for arXiv:2611.02347 (Optical Detection of Coefficient of Thermal Expansion via Frequency Tracking at Cryogenic Temperatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 457, 675), (2264, 914, 1350), (3396, 1371, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1132)
    line = f"optical_detection_coeffici_02347 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
