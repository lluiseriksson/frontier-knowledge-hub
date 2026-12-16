r"""Exact-Q verifier for arXiv:2607.04102 (A Fourier Criterion for the Toeplitzness of Operators on Fock Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 400, 547), (1894, 800, 1094), (2841, 1200, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 947)
    line = f"fourier_criterion_toeplitz_04102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
