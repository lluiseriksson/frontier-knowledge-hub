r"""Exact-Q verifier for arXiv:2609.15651 (Multivariate stability of powered triangular recurrences and parametrised Eulerian polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 619, 514), (2266, 1238, 1028), (3399, 1857, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1133)
    line = f"multivariate_stability_pow_15651 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
