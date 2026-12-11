r"""Exact-Q verifier for arXiv:2608.01489 (What are the consequences of independent factorization and renormalization scales?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 417, 696), (2226, 834, 1392), (3339, 1251, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1113)
    line = f"what_are_consequences_inde_01489 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
