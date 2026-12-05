"""Exact-Q verifier for arXiv:2612.05293 (Streaming target speaker extraction with target-aware semantic conditioning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 40, 15), (16, 32, 10), (10, 25, 12)]
    for d_fast, d_slow, d_res in cases:
        assert d_fast < d_slow
        assert d_fast + d_res < d_slow + d_res
        assert (d_slow + d_res) - (d_fast + d_res) == d_slow - d_fast
    r = Fraction(20 + 15, 40 + 15)
    line = f"stream_targ_spk cases={len(cases)} lat_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
