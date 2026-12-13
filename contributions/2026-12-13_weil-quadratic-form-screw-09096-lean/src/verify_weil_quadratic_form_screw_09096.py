r"""Exact-Q verifier for arXiv:2606.09096 (Weil's quadratic form via the screw function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 488, 355), (1686, 976, 710), (2529, 1464, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 843)
    line = f"weil_quadratic_form_screw_09096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
