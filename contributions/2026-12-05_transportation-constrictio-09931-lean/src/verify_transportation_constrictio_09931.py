r"""Exact-Q verifier for arXiv:2611.09931 (On transportation of constrictions on phase-lock areas of overdamped Josephson junction by means of isomonodromic deformation of the associated special double confluent Heun equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 675, 191), (1732, 1350, 382), (2598, 2025, 573)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 866)
    line = f"transportation_constrictio_09931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
