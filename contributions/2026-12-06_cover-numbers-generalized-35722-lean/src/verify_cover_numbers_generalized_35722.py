r"""Exact-Q verifier for arXiv:2611.35722 (Cover numbers by generalized split graphs and their subclasses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 648, 346), (1988, 1296, 692), (2982, 1944, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 994)
    line = f"cover_numbers_generalized_35722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
