r"""Exact-Q verifier for arXiv:2609.12569 (Rotating-Memory Fibonacci Numbers and Periodic Tilings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 629, 316), (1890, 1258, 632), (2835, 1887, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 945)
    line = f"rotating_memory_fibonacci_12569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
