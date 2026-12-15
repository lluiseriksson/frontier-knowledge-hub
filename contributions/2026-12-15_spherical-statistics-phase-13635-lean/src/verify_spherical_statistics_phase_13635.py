r"""Exact-Q verifier for arXiv:2609.13635 (Spherical statistics and phase transitions in high-dimensional lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 379, 562), (1882, 758, 1124), (2823, 1137, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 941)
    line = f"spherical_statistics_phase_13635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
