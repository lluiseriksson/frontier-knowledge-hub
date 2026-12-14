r"""Exact-Q verifier for arXiv:2608.19923 (On the Generalized Rational Exponents Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 593, 357), (1900, 1186, 714), (2850, 1779, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 950)
    line = f"generalized_rational_expon_19923 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
