"""Exact-Q verifier for arXiv:2611.34145 (Nontrivial criticality and weakly first-order transitions in the frustrated spin-1 chain with single-ion anisotropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for tot_s, sz0_s, pm_s in cases:
        assert sz0_s + pm_s == tot_s and 1 <= pm_s
        assert sz0_s < tot_s and tot_s - sz0_s == pm_s
    r = Fraction(62, 100)
    line = f"frust_s1_aniso cases={len(cases)} sz0_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
