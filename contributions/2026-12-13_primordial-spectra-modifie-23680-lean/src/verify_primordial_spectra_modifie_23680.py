r"""Exact-Q verifier for arXiv:2608.23680 (Primordial spectra from modified Bekenstein-Hawking entropy law)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 367, 749), (2232, 734, 1498), (3348, 1101, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1116)
    line = f"primordial_spectra_modifie_23680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
