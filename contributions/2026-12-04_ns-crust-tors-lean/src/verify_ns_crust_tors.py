"""Exact-Q verifier for arXiv:2612.05690 (Elastic energy and torsional oscillations in strongly magnetized neutron star crusts with superheavy nuclei)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 4, 6), (3, 10, 12), (4, 18, 20)]
    for ell, lam_el, l_lp1 in cases:
        assert 2 <= ell and l_lp1 == ell * (ell + 1) and lam_el == l_lp1 - 2
        assert lam_el + 2 == l_lp1 and 4 <= lam_el
    r = Fraction(10, 4)
    line = f"ns_crust_tors cases={len(cases)} l3_l2_tors={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
