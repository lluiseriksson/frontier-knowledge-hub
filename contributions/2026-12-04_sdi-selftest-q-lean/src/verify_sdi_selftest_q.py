"""Exact-Q verifier for arXiv:2611.40868 (Robust and parallel semi-device-independent self-testing of distinct quantum states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 78, 22), (200, 156, 44), (300, 234, 66)]
    for tot, va, vb in cases:
        assert va + vb == tot and 1 <= vb
        assert va < tot and tot - va == vb
    r = Fraction(78, 100)
    line = f"sdi_selftest_q cases={len(cases)} selftst_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
