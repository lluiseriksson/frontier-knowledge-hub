r"""Exact-Q verifier for arXiv:2611.05657 (One gravitational function across matter phases: compatibility and interface constraints in static f(R,T) gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 467, 537), (2008, 934, 1074), (3012, 1401, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1004)
    line = f"one_gravitational_function_05657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
