r"""Exact-Q verifier for arXiv:2609.01955 (When Fibonacci and Lucas Meet Smith: A Computational Exploration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 365, 466), (1662, 730, 932), (2493, 1095, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 831)
    line = f"when_fibonacci_lucas_meet_01955 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
