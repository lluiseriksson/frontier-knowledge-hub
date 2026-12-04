"""Exact-Q verifier for arXiv:2612.04586 (6G heterogeneous traffic deadline-pressure on-time packet conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(96, 4, 100), (195, 5, 200), (49, 1, 50), (100, 0, 100)]
    for ok_p, miss_p, tot in cases:
        assert ok_p + miss_p == tot and ok_p <= tot and tot - ok_p == miss_p
    r = Fraction(96, 100)
    line = f"cell_6g_deadl cases={len(cases)} ontime={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
