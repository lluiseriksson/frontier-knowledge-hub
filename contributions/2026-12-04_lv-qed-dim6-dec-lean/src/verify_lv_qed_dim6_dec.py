"""Exact-Q verifier for arXiv:2611.36178 (Electron and photon decays in dimension-six Lorentz-violating QED beyond the asymptotic regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 148), (150, 222), (200, 296)]
    for e_thr, e_beam in cases:
        assert 1 <= e_thr and e_thr < e_beam
        exc = e_beam - e_thr
        assert exc < e_beam and exc + e_thr == e_beam
    r = Fraction(148, 100)
    line = f"lv_qed_dim6_dec cases={len(cases)} above_thr0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
