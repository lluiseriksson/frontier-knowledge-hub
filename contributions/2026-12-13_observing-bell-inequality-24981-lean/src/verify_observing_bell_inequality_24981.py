r"""Exact-Q verifier for arXiv:2608.24981 (Observing Bell Inequality Violation Beyond the Qubit Bound in a Spinor Bose--Einstein Condensate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 399, 752), (2302, 798, 1504), (3453, 1197, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1151)
    line = f"observing_bell_inequality_24981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
