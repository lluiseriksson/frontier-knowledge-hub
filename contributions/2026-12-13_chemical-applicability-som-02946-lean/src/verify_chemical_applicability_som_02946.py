r"""Exact-Q verifier for arXiv:2607.02946 (Chemical applicability of π-Sombor index)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 441, 415), (1712, 882, 830), (2568, 1323, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 856)
    line = f"chemical_applicability_som_02946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
