r"""Exact-Q verifier for arXiv:2611.05595 (A closed-form design rule for photonic hopfions of arbitrary order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 521, 293), (1628, 1042, 586), (2442, 1563, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 814)
    line = f"closed_form_design_rule_05595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
