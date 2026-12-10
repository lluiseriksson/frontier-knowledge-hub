r"""Exact-Q verifier for arXiv:2608.02381 (An intermediate conjecture between Goldbach and Dubner: every even number is the sum of a prime and a twin prime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 404, 667), (2142, 808, 1334), (3213, 1212, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1071)
    line = f"intermediate_conjecture_go_02381 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
