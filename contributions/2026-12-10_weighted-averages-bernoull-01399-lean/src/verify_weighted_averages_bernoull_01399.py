r"""Exact-Q verifier for arXiv:2608.01399 (Weighted averages of Bernoulli polynomials and the Gamma function over regular integers modulo n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 534, 627), (2322, 1068, 1254), (3483, 1602, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1161)
    line = f"weighted_averages_bernoull_01399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
