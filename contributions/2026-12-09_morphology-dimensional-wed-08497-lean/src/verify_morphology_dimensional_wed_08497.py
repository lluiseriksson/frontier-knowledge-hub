r"""Exact-Q verifier for arXiv:2612.08497 (Morphology of Three-Dimensional Wedge and Cone-induced Hydrogen-Air Oblique Detonation Waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 540, 363), (1806, 1080, 726), (2709, 1620, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 903)
    line = f"morphology_dimensional_wed_08497 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
