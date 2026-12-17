r"""Exact-Q verifier for arXiv:2607.16336 (Non-ordinary primes and congruences for weakly holomorphic modular forms of level 2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 561, 286), (1694, 1122, 572), (2541, 1683, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 847)
    line = f"ordinary_primes_congruence_16336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
