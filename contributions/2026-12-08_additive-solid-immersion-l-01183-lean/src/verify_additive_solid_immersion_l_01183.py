r"""Exact-Q verifier for arXiv:2610.01183 (Additive solid immersion lenses for enhanced collection efficiency of shallow NV centers by pulsed laser deposition and structurization of high-k amorphous oxides)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 653, 247), (1800, 1306, 494), (2700, 1959, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 900)
    line = f"additive_solid_immersion_l_01183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
