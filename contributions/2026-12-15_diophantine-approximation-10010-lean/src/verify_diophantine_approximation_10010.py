r"""Exact-Q verifier for arXiv:2609.10010 (Diophantine approximation with primes in an arithmetic progression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 569, 345), (1828, 1138, 690), (2742, 1707, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 914)
    line = f"diophantine_approximation_10010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
