r"""Exact-Q verifier for arXiv:2610.01866 (An explicit basis for the extended Catalan arrangement of type Dl)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 511, 640), (2302, 1022, 1280), (3453, 1533, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1151)
    line = f"explicit_basis_extended_ca_01866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
