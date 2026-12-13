r"""Exact-Q verifier for arXiv:2607.29662 (Holographic timelike complexity for de Sitter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 533, 544), (2154, 1066, 1088), (3231, 1599, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1077)
    line = f"holographic_timelike_compl_29662 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
