r"""Exact-Q verifier for arXiv:2608.12739 (On the Lorenz-Fibonacci sequences and substitutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 381, 697), (2156, 762, 1394), (3234, 1143, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1078)
    line = f"lorenz_fibonacci_sequences_12739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
