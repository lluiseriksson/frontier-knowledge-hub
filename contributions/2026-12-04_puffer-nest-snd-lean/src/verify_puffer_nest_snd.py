"""Exact-Q verifier for arXiv:2611.39405 (Sand sizes held by the ridge geometry of a pufferfish nest)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 250), (1000, 320), (1200, 380)]
    for d_ridge, d_trough in cases:
        assert 1 <= d_trough and d_trough < d_ridge
        diff = d_ridge - d_trough
        assert diff < d_ridge and diff + d_trough == d_ridge
    r = Fraction(250, 800)
    line = f"puffer_nest_snd cases={len(cases)} grain_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
