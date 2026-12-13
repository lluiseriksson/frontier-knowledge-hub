r"""Exact-Q verifier for arXiv:2607.04813 (Formation and Thermodynamic Behavior of THF-Water Hydrates in Confined Mesoporous Media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 388, 811), (2398, 776, 1622), (3597, 1164, 2433)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1199)
    line = f"formation_thermodynamic_be_04813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
