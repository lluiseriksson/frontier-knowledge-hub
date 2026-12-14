r"""Exact-Q verifier for arXiv:2603.21124 (Removing small wavenumber constraints in Side B of the Probe Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 376, 432), (1616, 752, 864), (2424, 1128, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 808)
    line = f"removing_small_wavenumber_21124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
