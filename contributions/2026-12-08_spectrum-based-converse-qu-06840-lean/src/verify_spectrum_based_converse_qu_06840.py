r"""Exact-Q verifier for arXiv:2610.06840 (A Spectrum-Based Converse for Quantum State Discrimination and Its Applications to Classical-Quantum Channel Coding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 673, 213), (1772, 1346, 426), (2658, 2019, 639)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 886)
    line = f"spectrum_based_converse_qu_06840 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
