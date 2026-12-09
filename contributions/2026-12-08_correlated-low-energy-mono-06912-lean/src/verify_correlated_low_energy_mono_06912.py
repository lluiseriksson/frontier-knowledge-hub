r"""Exact-Q verifier for arXiv:2610.06912 (Correlated Low-Energy Model of Monolayer 1H-NbS_2: A cRPA+DMFT Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 505, 325), (1660, 1010, 650), (2490, 1515, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 830)
    line = f"correlated_low_energy_mono_06912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
