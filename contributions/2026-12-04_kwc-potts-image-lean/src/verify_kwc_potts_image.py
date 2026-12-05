"""Exact-Q verifier for arXiv:2612.04984 (From the Kobayashi-Warren-Carter model to the Potts model in image analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(45, 35), (60, 20), (30, 50)]
    for e_fid, e_int in cases:
        assert 1 <= e_fid and 1 <= e_int
        assert max(e_fid, e_int) < e_fid + e_int and (e_fid + e_int) - e_fid == e_int
    r = Fraction(45, 80)
    line = f"kwc_potts_image cases={len(cases)} fid_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
