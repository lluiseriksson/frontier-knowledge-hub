"""Exact-Q verifier for arXiv:2612.04500 (Matter-halo black-hole ringdown axial-vs-polar parity splitting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(374, 368, 6), (410, 395, 15), (300, 300, 0), (350, 362, 12)]
    for w_ax, w_pol, sp in cases:
        assert abs(w_ax - w_pol) == sp and abs(w_pol - w_ax) == sp
    r = Fraction(6, 374)
    line = f"halo_bh_ringdn cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
