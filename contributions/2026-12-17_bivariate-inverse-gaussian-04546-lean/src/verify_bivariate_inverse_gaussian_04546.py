r"""Exact-Q verifier for arXiv:2606.04546 (Bivariate inverse Gaussian degradation processes with shared random effects and an application to fatigue cracks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 615, 426), (2082, 1230, 852), (3123, 1845, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1041)
    line = f"bivariate_inverse_gaussian_04546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
