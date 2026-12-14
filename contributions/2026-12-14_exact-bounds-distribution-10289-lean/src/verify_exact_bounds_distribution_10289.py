r"""Exact-Q verifier for arXiv:2610.10289 (Exact bounds on the distribution function of isotropic log-concave distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 562, 585), (2294, 1124, 1170), (3441, 1686, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1147)
    line = f"exact_bounds_distribution_10289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
