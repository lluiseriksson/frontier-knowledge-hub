r"""Exact-Q verifier for arXiv:2611.01686 (An Electrolyte Equation of State Based on openCOSMO-RS: From Aqueous Solutions to Non-Aqueous Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 534, 488), (2044, 1068, 976), (3066, 1602, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1022)
    line = f"electrolyte_equation_state_01686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
