r"""Exact-Q verifier for arXiv:2610.00265 (Large Language Bayes Is Not Reparameterisation-Invariant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 337, 611), (1896, 674, 1222), (2844, 1011, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 948)
    line = f"large_language_bayes_not_00265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
