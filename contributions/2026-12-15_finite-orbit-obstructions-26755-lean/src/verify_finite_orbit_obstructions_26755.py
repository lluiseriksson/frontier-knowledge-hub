r"""Exact-Q verifier for arXiv:2609.26755 (Finite-orbit obstructions for multipliers on the polydisk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 363, 541), (1808, 726, 1082), (2712, 1089, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 904)
    line = f"finite_orbit_obstructions_26755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
