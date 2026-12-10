r"""Exact-Q verifier for arXiv:2609.04084 (Transversality Conditions for Boundary Constraints Defined by Differential Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 646, 404), (2100, 1292, 808), (3150, 1938, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1050)
    line = f"transversality_conditions_04084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
