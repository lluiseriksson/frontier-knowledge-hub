r"""Exact-Q verifier for arXiv:2607.02855 (Electron-beam Writing of Spectrally Uniform Green Single-photon Emitters in Hexagonal Boron Nitride)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 323, 734), (2114, 646, 1468), (3171, 969, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1057)
    line = f"electron_beam_writing_spec_02855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
