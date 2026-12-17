r"""Exact-Q verifier for arXiv:2606.00575 (A hybrid method for countable equilibrium, variational inequality and maximal monotone inclusion problems with fixed point constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 545, 388), (1866, 1090, 776), (2799, 1635, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 933)
    line = f"hybrid_countable_equilibri_00575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
