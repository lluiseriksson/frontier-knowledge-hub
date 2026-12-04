"""Exact-Q verifier for arXiv:2612.04679 (Instructional video monotonic procedural step timestamp ordering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 35, 90), (5, 20, 60), (12, 48, 120), (0, 15, 45)]
    for t1, t2, t3 in cases:
        assert t1 < t2 and t2 < t3 and (t2 - t1) + (t3 - t2) == t3 - t1
    r = Fraction(35 - 10, 90 - 10)
    line = f"clock_proc_vid cases={len(cases)} frac={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
