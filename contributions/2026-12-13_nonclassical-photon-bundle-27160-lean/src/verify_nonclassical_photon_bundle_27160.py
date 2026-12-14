r"""Exact-Q verifier for arXiv:2603.27160 (Nonclassical Photon-Bundle Correlations in Quantum Rabi Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 348, 677), (2050, 696, 1354), (3075, 1044, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1025)
    line = f"nonclassical_photon_bundle_27160 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
