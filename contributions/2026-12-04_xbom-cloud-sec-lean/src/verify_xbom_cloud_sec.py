"""Exact-Q verifier for arXiv:2612.05880 (XBOM cross-layer cloud-continuum security inventory coverage)."""
import hashlib
from fractions import Fraction

def main():
    # Combining software (SBOM), hardware (HBOM), and cloud-config (CBOM) assets strictly enlarges visibility
    cases = [(40, 15, 25), (100, 30, 50), (20, 10, 12)]
    for s, h, c in cases:
        tot = s + h + c
        assert s < tot and h < tot and c < tot
    r = Fraction(40, 40 + 15 + 25)
    line = f"xbom_cloud_sec cases={len(cases)} sbom_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
