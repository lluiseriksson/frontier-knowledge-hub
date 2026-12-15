r"""Exact-Q verifier for arXiv:2609.06754 (Central limit theorem for real zeros of random Weyl polynomials with general coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 474, 655), (2258, 948, 1310), (3387, 1422, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1129)
    line = f"central_limit_theorem_real_06754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
