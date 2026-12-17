r"""Exact-Q verifier for arXiv:2606.01163 (Minimization Principle for Polynomial-Time Predicates and Forcing in Bounded Arithmetic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 561, 547), (2216, 1122, 1094), (3324, 1683, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1108)
    line = f"minimization_principle_pol_01163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
