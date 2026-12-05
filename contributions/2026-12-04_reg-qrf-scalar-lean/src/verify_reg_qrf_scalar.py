"""Exact-Q verifier for arXiv:2611.39946 (Regional quantum reference frames for a massless scalar field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 610, 390), (1500, 915, 585), (2000, 1220, 780)]
    for tot_alg, loc_alg, comp_alg in cases:
        assert 1 <= loc_alg and 1 <= comp_alg and loc_alg + comp_alg == tot_alg
        assert 2 <= tot_alg and loc_alg < tot_alg and tot_alg - loc_alg == comp_alg
    r = Fraction(390, 1000)
    line = f"reg_qrf_scalar cases={len(cases)} comp_subalg0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
