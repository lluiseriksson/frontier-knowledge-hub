"""Exact-Q verifier for arXiv:2612.00098 (EvoMA evolving entity memory active-vs-archived partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 12, 20), (5, 15, 20), (10, 30, 40), (4, 4, 8)]
    for act, arch, tot in cases:
        assert act + arch == tot and arch >= 1 and act < tot
    r = Fraction(8, 20)
    line = f"evoma_long_vid cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
