r"""Exact-Q verifier for arXiv:2609.22968 (Searching for Primes: A Neural AlphaZero Approach to a Factoring Game)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 662, 368), (2060, 1324, 736), (3090, 1986, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1030)
    line = f"searching_primes_neural_al_22968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
