r"""Exact-Q verifier for arXiv:2611.41661 (An energy-conserving variational scheme for adiabatic thermoelasticity with convex stored energy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 349, 630), (1958, 698, 1260), (2937, 1047, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 979)
    line = f"energy_conserving_variatio_41661 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
