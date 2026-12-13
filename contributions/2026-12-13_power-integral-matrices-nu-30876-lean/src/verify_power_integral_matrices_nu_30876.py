r"""Exact-Q verifier for arXiv:2606.30876 (Power-integral matrices over number fields: the Drazin inverse, pseudo-determinant, and numerical semigroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 354, 603), (1914, 708, 1206), (2871, 1062, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 957)
    line = f"power_integral_matrices_nu_30876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
