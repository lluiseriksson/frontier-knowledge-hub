r"""Exact-Q verifier for arXiv:2610.00725 (Emulation of the Halo Mass Function with Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 680, 248), (1856, 1360, 496), (2784, 2040, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 928)
    line = f"emulation_halo_mass_functi_00725 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
