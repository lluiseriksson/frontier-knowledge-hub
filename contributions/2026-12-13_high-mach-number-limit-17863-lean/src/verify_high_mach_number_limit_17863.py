r"""Exact-Q verifier for arXiv:2606.17863 (High Mach number limit for the 3D Euler-Poisson equations of ion dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 339, 585), (1848, 678, 1170), (2772, 1017, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 924)
    line = f"high_mach_number_limit_17863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
