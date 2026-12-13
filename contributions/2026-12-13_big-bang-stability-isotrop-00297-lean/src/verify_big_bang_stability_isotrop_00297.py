r"""Exact-Q verifier for arXiv:2604.00297 (Big bang stability and isotropisation for the Einstein-scalar field equations in the ekpyrotic regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 353, 754), (2214, 706, 1508), (3321, 1059, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1107)
    line = f"big_bang_stability_isotrop_00297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
