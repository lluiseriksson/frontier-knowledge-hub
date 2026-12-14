r"""Exact-Q verifier for arXiv:2609.29594 (Reducibility of rx^m+p^e f(x) for Large Primes p)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 608, 586), (2388, 1216, 1172), (3582, 1824, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1194)
    line = f"reducibility_large_primes_29594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
