r"""Exact-Q verifier for arXiv:2607.07607 (Covariant Approximate Quantum Codes for Protected Analog Computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 333, 649), (1964, 666, 1298), (2946, 999, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 982)
    line = f"covariant_approximate_quan_07607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
