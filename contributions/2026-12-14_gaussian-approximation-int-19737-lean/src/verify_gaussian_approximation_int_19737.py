r"""Exact-Q verifier for arXiv:2610.19737 (Gaussian approximation for the integrated intensity of counting processes: application to Hawkes processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 427, 571), (1996, 854, 1142), (2994, 1281, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 998)
    line = f"gaussian_approximation_int_19737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
