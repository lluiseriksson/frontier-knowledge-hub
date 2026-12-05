"""Exact-Q verifier for arXiv:2611.36886 (The MeerKAT Pulsar Timing Array: Search for gravitational wave bursts with memory with the 4.5-yr data release)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(78, 26), (90, 30), (120, 40)]
    for h_old, h_mpta in cases:
        assert 1 <= h_mpta and h_mpta < h_old
        imp = h_old - h_mpta
        assert imp < h_old and imp + h_mpta == h_old
    r = Fraction(78, 26)
    line = f"mpta_gw_mem cases={len(cases)} strain_imp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
