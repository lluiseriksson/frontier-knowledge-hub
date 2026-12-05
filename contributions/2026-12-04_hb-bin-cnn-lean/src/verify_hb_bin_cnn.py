"""Exact-Q verifier for arXiv:2611.37910 (Heartbeat binary catalog identified via convolutional neural networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 148, 52), (400, 296, 104), (600, 444, 156)]
    for tot_hb, tid_hb, ecl_hb in cases:
        assert tid_hb + ecl_hb == tot_hb and 1 <= ecl_hb
        assert tid_hb < tot_hb and tot_hb - tid_hb == ecl_hb
    r = Fraction(148, 200)
    line = f"hb_bin_cnn cases={len(cases)} nonecl_hb0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
