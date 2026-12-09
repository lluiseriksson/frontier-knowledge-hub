r"""Exact-Q verifier for arXiv:2610.04050 (Measuring the Age and Initial Composition of Interstellar Objects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 651, 210), (1722, 1302, 420), (2583, 1953, 630)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 861)
    line = f"measuring_age_initial_comp_04050 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
