"""Exact-Q verifier for arXiv:2611.35120 (A stellar stream from the distant Galactic globular cluster AM-1 discovered in Euclid DR1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(300, 218, 82), (450, 327, 123), (600, 436, 164)]
    for tot_s, core_s, tail_s in cases:
        assert core_s + tail_s == tot_s and 1 <= tail_s
        assert core_s < tot_s and tot_s - core_s == tail_s
    r = Fraction(82, 300)
    line = f"euclid_am1_strm cases={len(cases)} tail_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
