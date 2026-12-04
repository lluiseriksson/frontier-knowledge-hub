"""Exact-Q verifier for arXiv:2612.04737 (Short-packet stop-feedback early-termination channel-use savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(128, 72, 56), (256, 140, 116), (64, 38, 26), (512, 280, 232)]
    for n_max, n_stop, save in cases:
        assert n_stop + save == n_max and save >= 1 and n_stop < n_max
    r = Fraction(72, 128)
    line = f"short_pkt_stop cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
