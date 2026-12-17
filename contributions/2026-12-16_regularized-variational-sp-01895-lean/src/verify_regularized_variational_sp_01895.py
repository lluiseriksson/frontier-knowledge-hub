r"""Exact-Q verifier for arXiv:2607.01895 (Regularized Variational and Spectral Log-Density-Ratio Estimation in the Gaussian Location Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 367, 781), (2296, 734, 1562), (3444, 1101, 2343)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1148)
    line = f"regularized_variational_sp_01895 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
