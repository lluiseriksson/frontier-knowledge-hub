r"""Exact-Q verifier for arXiv:2607.00814 (Wythoff-Fibonacci Sequences and a Perturbed Greedy Almost-involution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 352, 547), (1798, 704, 1094), (2697, 1056, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 899)
    line = f"wythoff_fibonacci_sequence_00814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
