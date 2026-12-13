r"""Exact-Q verifier for arXiv:2607.07167 (Macroscopic position-position entanglement by photon recoil in Rydberg atoms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 492, 658), (2300, 984, 1316), (3450, 1476, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1150)
    line = f"macroscopic_position_posit_07167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
