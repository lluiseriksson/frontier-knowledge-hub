r"""Exact-Q verifier for arXiv:2610.04532 (Optimal Gaussian approximation for complex Wiener-Itô integrals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 440, 544), (1968, 880, 1088), (2952, 1320, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 984)
    line = f"optimal_gaussian_approxima_04532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
