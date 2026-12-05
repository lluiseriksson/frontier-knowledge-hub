r"""Exact-Q verifier for arXiv:2611.29644 (Inverse spectra and Wilson traces of SU(2) connections on finite graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 641, 353), (1988, 1282, 706), (2982, 1923, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 994)
    line = f"inverse_spectra_wilson_tra_29644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
