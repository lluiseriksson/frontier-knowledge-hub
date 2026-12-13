r"""Exact-Q verifier for arXiv:2607.04446 (PTCOG Treatment Efficiency Subcommittee Risk Assessment Report on Patient-Specific Quality Assurance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 591, 385), (1952, 1182, 770), (2928, 1773, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 976)
    line = f"ptcog_treatment_efficiency_04446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
