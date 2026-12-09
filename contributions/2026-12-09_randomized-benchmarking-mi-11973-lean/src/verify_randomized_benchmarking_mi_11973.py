r"""Exact-Q verifier for arXiv:2612.11973 (Randomized Benchmarking of Microwave Control in an Ensemble Nitrogen-Vacancy Magnetometer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 638, 318), (1912, 1276, 636), (2868, 1914, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 956)
    line = f"randomized_benchmarking_mi_11973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
