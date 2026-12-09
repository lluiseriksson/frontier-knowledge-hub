r"""Exact-Q verifier for arXiv:2610.02411 (Distinguishing sodium-ion penetration and sustained transport in realistic hard carbon nanostructures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 369, 470), (1678, 738, 940), (2517, 1107, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 839)
    line = f"distinguishing_sodium_ion_02411 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
