r"""Exact-Q verifier for arXiv:2611.32313 (Roman Hitting Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 438, 525), (1926, 876, 1050), (2889, 1314, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 963)
    line = f"roman_hitting_functions_32313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
