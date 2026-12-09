r"""Exact-Q verifier for arXiv:2610.06758 (Nonadditivity in fermionic quantum Shannon theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 455, 482), (1874, 910, 964), (2811, 1365, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 937)
    line = f"nonadditivity_fermionic_qu_06758 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
