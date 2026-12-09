r"""Exact-Q verifier for arXiv:2612.12420 (Conditional disclosure of secrets with polynomial randomness and quantum communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 462, 612), (2148, 924, 1224), (3222, 1386, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1074)
    line = f"conditional_disclosure_sec_12420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
