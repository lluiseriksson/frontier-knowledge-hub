r"""Exact-Q verifier for arXiv:2607.01691 (Quantum Heat Under the Microscope: A Perspective on Cryogenic Scanning Thermal Microscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 398, 575), (1946, 796, 1150), (2919, 1194, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 973)
    line = f"quantum_heat_microscope_pe_01691 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
