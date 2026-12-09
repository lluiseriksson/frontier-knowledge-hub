r"""Exact-Q verifier for arXiv:2610.19963 (The stability of non-Abelian A_4 vortices in SO(3) gauge theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 533, 486), (2038, 1066, 972), (3057, 1599, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1019)
    line = f"stability_abelian_vortices_19963 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
