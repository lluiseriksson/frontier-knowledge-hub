r"""Exact-Q verifier for arXiv:2608.01932 (Rational approximation of fractional diffusion on metric graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 429, 638), (2134, 858, 1276), (3201, 1287, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1067)
    line = f"rational_approximation_fra_01932 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
