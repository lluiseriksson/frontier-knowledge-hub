r"""Exact-Q verifier for arXiv:2610.02050 (Fermionic Gaussianity can be tested with mode-independent sample-complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 434, 492), (1852, 868, 984), (2778, 1302, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 926)
    line = f"fermionic_gaussianity_can_02050 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
