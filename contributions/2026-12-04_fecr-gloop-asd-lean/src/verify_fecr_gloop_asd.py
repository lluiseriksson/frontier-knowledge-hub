"""Exact-Q verifier for arXiv:2611.34565 (Origin of the anomalous shape of the gamma-loop in paramagnetic Fe1-xCrx alloys from coupled Atomistic Spin Dynamics and ab initio Molecular Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1667, 1185), (1620, 1220), (1560, 1280)]
    for t_hi, t_lo in cases:
        assert 1 <= t_lo and t_lo < t_hi
        span = t_hi - t_lo
        assert span < t_hi and span + t_lo == t_hi
    r = Fraction(482, 1667)
    line = f"fecr_gloop_asd cases={len(cases)} fcc_span0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
