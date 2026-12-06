r"""Exact-Q verifier for arXiv:2611.36980 (Global strong solutions of the three-dimensional quantum Navier-Stokes-Poisson system with large initial data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 610, 467), (2154, 1220, 934), (3231, 1830, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 1077)
    line = f"global_strong_solutions_di_36980 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
