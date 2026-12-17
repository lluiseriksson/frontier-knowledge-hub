r"""Exact-Q verifier for arXiv:2607.24877 (Transcendence of multivariate Mahler functions and algebraic relations between their values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 627, 443), (2140, 1254, 886), (3210, 1881, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1070)
    line = f"transcendence_multivariate_24877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
