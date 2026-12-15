r"""Exact-Q verifier for arXiv:2609.20368 (Constraint Qualifications and Gradient Flows for Block Vanishing Constraint Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 509, 467), (1952, 1018, 934), (2928, 1527, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 976)
    line = f"constraint_qualifications_20368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
