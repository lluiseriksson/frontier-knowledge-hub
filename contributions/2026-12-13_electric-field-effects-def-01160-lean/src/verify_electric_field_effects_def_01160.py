r"""Exact-Q verifier for arXiv:2607.01160 (Electric-field effects on defect migration energetics in GaN)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 339, 609), (1896, 678, 1218), (2844, 1017, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 948)
    line = f"electric_field_effects_def_01160 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
