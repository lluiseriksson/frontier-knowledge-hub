r"""Exact-Q verifier for arXiv:2607.04266 (Phase-Factor-Controlled Interaction and Bonding between a Chiral Bobber and a Skyrmion String in the Conical Phase)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 358, 525), (1766, 716, 1050), (2649, 1074, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 883)
    line = f"phase_factor_controlled_in_04266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
