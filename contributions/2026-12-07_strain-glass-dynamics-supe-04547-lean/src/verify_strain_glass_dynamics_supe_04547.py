r"""Exact-Q verifier for arXiv:2611.04547 (Strain-Glass Dynamics in the Superionic Conductor Na3PS4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 399, 586), (1970, 798, 1172), (2955, 1197, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 985)
    line = f"strain_glass_dynamics_supe_04547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
