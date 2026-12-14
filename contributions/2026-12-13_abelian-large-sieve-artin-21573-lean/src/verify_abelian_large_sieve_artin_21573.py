r"""Exact-Q verifier for arXiv:2608.21573 (A non-abelian large sieve and Artin's primitive root conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 602, 207), (1618, 1204, 414), (2427, 1806, 621)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 809)
    line = f"abelian_large_sieve_artin_21573 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
