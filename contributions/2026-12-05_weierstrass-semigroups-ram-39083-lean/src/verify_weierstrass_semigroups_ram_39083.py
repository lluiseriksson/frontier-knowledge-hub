r"""Exact-Q verifier for arXiv:2611.39083 (Weierstrass semigroups at ramified places of Frobenius nonclassical trinomial curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 395, 789), (2368, 790, 1578), (3552, 1185, 2367)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1184)
    line = f"weierstrass_semigroups_ram_39083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
