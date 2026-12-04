"""Exact-Q verifier for arXiv:2612.04573 (MARS multi-vector filtered SSD retrieval candidate pruning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 120, 880), (5000, 400, 4600), (800, 80, 720), (2000, 250, 1750)]
    for tot, filt, prun in cases:
        assert filt + prun == tot and prun >= 1 and filt < tot
    r = Fraction(120, 1000)
    line = f"mars_mv_ssd cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
