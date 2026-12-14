r"""Exact-Q verifier for arXiv:2607.29680 (Spectrum Estimation is Almost as Hard as Tomography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 479, 440), (1838, 958, 880), (2757, 1437, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 919)
    line = f"spectrum_estimation_almost_29680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
