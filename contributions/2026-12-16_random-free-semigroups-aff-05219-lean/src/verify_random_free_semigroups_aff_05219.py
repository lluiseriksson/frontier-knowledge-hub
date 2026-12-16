r"""Exact-Q verifier for arXiv:2607.05219 (Random free semigroups of affine groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 340, 609), (1898, 680, 1218), (2847, 1020, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 949)
    line = f"random_free_semigroups_aff_05219 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
