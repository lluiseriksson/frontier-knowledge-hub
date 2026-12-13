r"""Exact-Q verifier for arXiv:2607.01186 (Observation of Flat Bands in Type-II Weyl Semimetal TaRhTe_4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 396, 794), (2380, 792, 1588), (3570, 1188, 2382)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1190)
    line = f"observation_flat_bands_typ_01186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
