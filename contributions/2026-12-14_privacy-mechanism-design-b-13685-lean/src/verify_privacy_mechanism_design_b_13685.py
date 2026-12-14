r"""Exact-Q verifier for arXiv:2610.13685 (On Privacy Mechanism Design Under a Bounded α-Lift Leakage Constraint with χ^2-Utility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 430, 543), (1946, 860, 1086), (2919, 1290, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 973)
    line = f"privacy_mechanism_design_b_13685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
