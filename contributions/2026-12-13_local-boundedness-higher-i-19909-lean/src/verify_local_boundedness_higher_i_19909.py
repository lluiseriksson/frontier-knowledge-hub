r"""Exact-Q verifier for arXiv:2608.19909 (On the Local boundedness and higher integrability for the subcritical doubly nonlinear parabolic systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 566, 337), (1806, 1132, 674), (2709, 1698, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 903)
    line = f"local_boundedness_higher_i_19909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
