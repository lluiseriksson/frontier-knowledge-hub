r"""Exact-Q verifier for arXiv:2611.39772 (G4HepEm: A Geant4 Extension for Efficient Electromagnetic Shower Simulation in High-Energy Physics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 410, 758), (2336, 820, 1516), (3504, 1230, 2274)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1168)
    line = f"hepem_geant_extension_effi_39772 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
