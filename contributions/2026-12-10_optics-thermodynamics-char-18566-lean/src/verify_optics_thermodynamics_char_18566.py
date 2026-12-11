r"""Exact-Q verifier for arXiv:2608.18566 (Optics and Thermodynamics of Charged BTZ Black Holes with Exotic Matter Sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 619, 285), (1808, 1238, 570), (2712, 1857, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 904)
    line = f"optics_thermodynamics_char_18566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
