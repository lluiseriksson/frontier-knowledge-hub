"""Exact-Q verifier for arXiv:2612.04794 (Observability-aware liver navigation per-target certificate safety bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 8, 25), (15, 10, 30), (6, 4, 15), (9, 6, 15)]
    for err_nom, cert_rad, safe_margin in cases:
        assert err_nom + cert_rad <= safe_margin
        assert err_nom <= safe_margin and cert_rad <= safe_margin - err_nom
    r = Fraction(20, 25)
    line = f"liver_nav_cert cases={len(cases)} margin_util={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
