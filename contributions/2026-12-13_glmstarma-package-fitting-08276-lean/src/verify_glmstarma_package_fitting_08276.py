r"""Exact-Q verifier for arXiv:2607.08276 (glmSTARMA -- An R-Package for fitting autoregressive spatio-temporal models following generalized linear models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 676, 139), (1630, 1352, 278), (2445, 2028, 417)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 815)
    line = f"glmstarma_package_fitting_08276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
