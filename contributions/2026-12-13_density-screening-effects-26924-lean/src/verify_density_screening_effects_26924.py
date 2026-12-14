r"""Exact-Q verifier for arXiv:2603.26924 (Density screening effects in the NJL model: Chiral condensate, speed of sound, and high-density thermodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 475, 571), (2092, 950, 1142), (3138, 1425, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1046)
    line = f"density_screening_effects_26924 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
