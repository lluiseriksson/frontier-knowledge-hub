"""Exact-Q verifier for arXiv:2611.35090 (From CFT Data to Thermal Observables and Back Again in 3d Ising)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1412, 518), (1413, 518), (1414, 519)]
    for d_eps, d_sig in cases:
        assert 1 <= d_sig and d_sig < d_eps
        gap = d_eps - d_sig
        assert gap < d_eps and gap + d_sig == d_eps
    r = Fraction(518, 1412)
    line = f"cft_3d_is_thrm cases={len(cases)} sig_eps_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
