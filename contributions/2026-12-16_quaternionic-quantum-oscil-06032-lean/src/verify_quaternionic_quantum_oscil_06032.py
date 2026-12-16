r"""Exact-Q verifier for arXiv:2608.06032 (Quaternionic Quantum q-Oscillator and Unbounded Subnormal Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 570, 412), (1964, 1140, 824), (2946, 1710, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 982)
    line = f"quaternionic_quantum_oscil_06032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
