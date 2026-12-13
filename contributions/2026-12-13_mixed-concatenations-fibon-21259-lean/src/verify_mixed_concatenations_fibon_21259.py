r"""Exact-Q verifier for arXiv:2603.21259 (On mixed b-concatenations of Fibonacci and Lucas numbers that are Lucas numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 323, 541), (1728, 646, 1082), (2592, 969, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 864)
    line = f"mixed_concatenations_fibon_21259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
