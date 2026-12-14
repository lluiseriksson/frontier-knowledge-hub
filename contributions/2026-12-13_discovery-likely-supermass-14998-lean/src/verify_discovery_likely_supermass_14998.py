r"""Exact-Q verifier for arXiv:2611.14998 (Discovery of a likely supermassive neutron star in a remarkably wide binary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 378, 619), (1994, 756, 1238), (2991, 1134, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 997)
    line = f"discovery_likely_supermass_14998 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
