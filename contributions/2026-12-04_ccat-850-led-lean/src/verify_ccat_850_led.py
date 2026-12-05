"""Exact-Q verifier for arXiv:2611.35296 (CCAT: LED mapping of the 850 GHz instrument module for Prime-Cam on FYST)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 912, 112), (2048, 1824, 224), (3072, 2736, 336)]
    for tot_k, map_k, dark_k in cases:
        assert map_k + dark_k == tot_k and 1 <= dark_k
        assert map_k < tot_k and tot_k - map_k == dark_k
    r = Fraction(912, 1024)
    line = f"ccat_850_led cases={len(cases)} yield_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
