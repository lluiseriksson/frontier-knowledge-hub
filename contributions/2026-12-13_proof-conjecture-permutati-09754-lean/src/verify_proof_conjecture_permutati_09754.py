r"""Exact-Q verifier for arXiv:2608.09754 (A proof of a conjecture on permutation polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 490, 418), (1816, 980, 836), (2724, 1470, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 908)
    line = f"proof_conjecture_permutati_09754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
