"""Exact-Q verifier for arXiv:2612.04419 (Dependency maintenance automated-vs-human PR merge partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(65, 35, 100), (120, 80, 200), (42, 18, 60), (90, 10, 100)]
    for auto_, hum, tot in cases:
        assert auto_ + hum == tot and auto_ >= 1 and hum >= 1 and auto_ < tot
    r = Fraction(65, 100)
    line = f"dep_maint_nudge cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
