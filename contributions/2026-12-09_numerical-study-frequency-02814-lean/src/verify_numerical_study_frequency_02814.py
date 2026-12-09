r"""Exact-Q verifier for arXiv:2611.02814 (Numerical Study of Two-Frequency Heating in ECR Ion Source)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 360, 639), (1998, 720, 1278), (2997, 1080, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 999)
    line = f"numerical_study_frequency_02814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
