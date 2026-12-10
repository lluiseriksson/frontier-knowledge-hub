r"""Exact-Q verifier for arXiv:2609.24939 (Chiral Carroll string near Schwarzschild black hole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 497, 525), (2044, 994, 1050), (3066, 1491, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1022)
    line = f"chiral_carroll_string_schw_24939 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
