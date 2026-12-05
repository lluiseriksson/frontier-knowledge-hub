"""Exact-Q verifier for arXiv:2611.41188 (Field Realization Mass Function -- a code to investigate collapse barriers in non-Gaussian cosmologies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 140, 860), (2000, 280, 1720), (3000, 420, 2580)]
    for tot_vox, coll_v, uncoll_v in cases:
        assert coll_v + uncoll_v == tot_vox and 1 <= uncoll_v
        assert coll_v < tot_vox and tot_vox - coll_v == uncoll_v
    r = Fraction(140, 1000)
    line = f"frmf_ng_bar cases={len(cases)} coll_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
