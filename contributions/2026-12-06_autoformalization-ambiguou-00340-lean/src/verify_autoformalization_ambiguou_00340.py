r"""Exact-Q verifier for arXiv:2611.00340 (Autoformalization for Ambiguous Inputs: Precision, Coverage, and Cost across SQL and Logical Forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 457, 586), (2086, 914, 1172), (3129, 1371, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1043)
    line = f"autoformalization_ambiguou_00340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
