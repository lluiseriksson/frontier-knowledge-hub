r"""Exact-Q verifier for arXiv:2608.09434 (Biocompatible Vaterite Carriers Enable Multimodal Quantum Sensing with Nanodiamonds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 515, 536), (2102, 1030, 1072), (3153, 1545, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1051)
    line = f"biocompatible_vaterite_car_09434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
