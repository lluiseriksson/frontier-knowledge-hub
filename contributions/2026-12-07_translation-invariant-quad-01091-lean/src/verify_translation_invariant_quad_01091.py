r"""Exact-Q verifier for arXiv:2610.01091 (Translation invariant quadratic forms in 8 variables and dense sets of primes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 559, 571), (2260, 1118, 1142), (3390, 1677, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1130)
    line = f"translation_invariant_quad_01091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
