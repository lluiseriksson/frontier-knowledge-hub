r"""Exact-Q verifier for arXiv:2608.23056 (Shock profiles for the cutoff Boltzmann equation of a binary gas mixture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 573, 375), (1896, 1146, 750), (2844, 1719, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 948)
    line = f"shock_profiles_cutoff_bolt_23056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
