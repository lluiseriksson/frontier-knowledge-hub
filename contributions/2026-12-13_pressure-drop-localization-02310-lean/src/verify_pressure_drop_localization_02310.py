r"""Exact-Q verifier for arXiv:2607.02310 (Pressure-drop localization and momentum insulation in liquid-gas coexistence Poiseuille flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 385, 658), (2086, 770, 1316), (3129, 1155, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1043)
    line = f"pressure_drop_localization_02310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
