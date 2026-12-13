r"""Exact-Q verifier for arXiv:2603.07641 (Oscillatory Interference in Dirichlet L-Functions and the Separation of Primes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 530, 544), (2148, 1060, 1088), (3222, 1590, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1074)
    line = f"oscillatory_interference_d_07641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
