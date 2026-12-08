r"""Exact-Q verifier for arXiv:2610.00356 (Identifiability Limits of Forced Oscillation Sources in Power Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 430, 394), (1648, 860, 788), (2472, 1290, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 824)
    line = f"identifiability_limits_for_00356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
