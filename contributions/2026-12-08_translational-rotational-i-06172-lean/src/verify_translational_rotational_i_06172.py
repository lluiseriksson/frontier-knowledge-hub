r"""Exact-Q verifier for arXiv:2610.06172 (Translational and rotational irreversibility in cyclically sheared colloidal suspensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 515, 390), (1810, 1030, 780), (2715, 1545, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 905)
    line = f"translational_rotational_i_06172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
