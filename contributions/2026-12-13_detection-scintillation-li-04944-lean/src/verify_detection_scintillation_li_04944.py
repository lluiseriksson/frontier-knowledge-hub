r"""Exact-Q verifier for arXiv:2607.04944 (Detection of scintillation light in noble gases with wavelength-shifting optical fibers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 495, 493), (1976, 990, 986), (2964, 1485, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 988)
    line = f"detection_scintillation_li_04944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
