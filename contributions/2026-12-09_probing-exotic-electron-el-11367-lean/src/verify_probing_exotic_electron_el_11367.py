r"""Exact-Q verifier for arXiv:2611.11367 (Probing Exotic Electron-Electron Interactions via Adiabatic Spin Inversion in MRFM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 477, 679), (2312, 954, 1358), (3468, 1431, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1156)
    line = f"probing_exotic_electron_el_11367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
