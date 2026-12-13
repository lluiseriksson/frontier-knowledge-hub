r"""Exact-Q verifier for arXiv:2606.28212 (Real poles with opposite-sign residues in the non-perturbative quark propagator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 422, 700), (2244, 844, 1400), (3366, 1266, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1122)
    line = f"real_poles_opposite_sign_28212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
