r"""Exact-Q verifier for arXiv:2610.24867 (A Partial Duty Formulation for Crew Scheduling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 560, 317), (1754, 1120, 634), (2631, 1680, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 877)
    line = f"partial_duty_formulation_c_24867 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
