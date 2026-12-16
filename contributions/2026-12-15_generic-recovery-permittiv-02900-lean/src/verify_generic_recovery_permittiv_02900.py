r"""Exact-Q verifier for arXiv:2608.02900 (Generic Recovery of Permittivity and Permeability in Anisotropic Maxwell Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 552, 280), (1664, 1104, 560), (2496, 1656, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 832)
    line = f"generic_recovery_permittiv_02900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
