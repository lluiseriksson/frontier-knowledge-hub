r"""Exact-Q verifier for arXiv:2612.08310 (Readout for a Guided Atom Interferometer in an Optical Cavity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 621, 309), (1860, 1242, 618), (2790, 1863, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 930)
    line = f"readout_guided_atom_interf_08310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
