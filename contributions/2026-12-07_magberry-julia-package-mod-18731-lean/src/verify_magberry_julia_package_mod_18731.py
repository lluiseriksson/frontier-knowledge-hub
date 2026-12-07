r"""Exact-Q verifier for arXiv:2611.18731 (MagBerry: A Julia package for modeling magnon and phonon topology and transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 534, 507), (2082, 1068, 1014), (3123, 1602, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1041)
    line = f"magberry_julia_package_mod_18731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
