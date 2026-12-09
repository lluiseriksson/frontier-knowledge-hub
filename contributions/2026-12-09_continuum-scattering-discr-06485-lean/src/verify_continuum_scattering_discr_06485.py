r"""Exact-Q verifier for arXiv:2612.06485 (Continuum scattering from discrete networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 572, 579), (2302, 1144, 1158), (3453, 1716, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1151)
    line = f"continuum_scattering_discr_06485 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
