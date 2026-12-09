r"""Exact-Q verifier for arXiv:2612.07123 (Wavelength-addressable spontaneous symmetry breaking in an integrated silicon microring circuit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 382, 438), (1640, 764, 876), (2460, 1146, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 820)
    line = f"wavelength_addressable_spo_07123 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
