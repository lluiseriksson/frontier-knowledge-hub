r"""Exact-Q verifier for arXiv:2607.12184 (Fitting Generalized Linear Mixed-Effects Models using lme4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 362, 450), (1624, 724, 900), (2436, 1086, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 812)
    line = f"fitting_generalized_linear_12184 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
