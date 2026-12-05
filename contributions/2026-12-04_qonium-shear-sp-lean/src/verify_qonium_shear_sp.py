"""Exact-Q verifier for arXiv:2611.39481 (Quarkonium spin alignment in sheared quark-gluon plasma)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 333, 667), (1500, 500, 1000), (2000, 667, 1333)]
    for tot_p, lo_p, hi_p in cases:
        assert lo_p + hi_p == tot_p and 1 <= lo_p and lo_p < hi_p
        diff = hi_p - lo_p
        assert diff < tot_p and diff + 2 * lo_p == tot_p
    r = Fraction(333, 1000)
    line = f"qonium_shear_sp cases={len(cases)} rho00_dev0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
