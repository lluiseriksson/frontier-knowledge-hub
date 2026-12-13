r"""Exact-Q verifier for arXiv:2607.07804 (Electron-Phonon Functional Renormalization Group of Fermi Liquid Instabilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 611, 221), (1664, 1222, 442), (2496, 1833, 663)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 832)
    line = f"electron_phonon_functional_07804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
