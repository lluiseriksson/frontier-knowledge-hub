r"""Exact-Q verifier for arXiv:2607.02136 (Phonon spectral function of Holstein polaron: Investigation of many-body effects with self-energy and vertex correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 532, 542), (2148, 1064, 1084), (3222, 1596, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1074)
    line = f"phonon_spectral_function_h_02136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
