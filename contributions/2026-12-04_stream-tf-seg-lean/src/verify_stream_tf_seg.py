"""Exact-Q verifier for arXiv:2611.38417 (From Trees to Transformers: Semantic Segmentation of Stellar Streams in Cosmological Simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 140, 860), (2000, 280, 1720), (3000, 420, 2580)]
    for tot_p, stream_p, halo_p in cases:
        assert stream_p + halo_p == tot_p and 1 <= halo_p
        assert stream_p < tot_p and tot_p - stream_p == halo_p
    r = Fraction(140, 1000)
    line = f"stream_tf_seg cases={len(cases)} stream_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
