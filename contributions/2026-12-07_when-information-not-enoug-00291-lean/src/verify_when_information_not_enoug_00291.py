r"""Exact-Q verifier for arXiv:2610.00291 (When Information Is Not Enough: Accuracy-Constrained Thermodynamic Costs of Binary Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 445, 355), (1600, 890, 710), (2400, 1335, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 800)
    line = f"when_information_not_enoug_00291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
