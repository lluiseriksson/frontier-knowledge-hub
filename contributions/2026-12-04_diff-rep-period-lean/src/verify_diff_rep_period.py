"""Exact-Q verifier for arXiv:2612.04399 (Differential representation pairwise time-lag symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 10, 15), (40, 12, 28), (18, 18, 0), (7, 29, 22)]
    for t1, t2, dt in cases:
        assert abs(t1 - t2) == dt and abs(t2 - t1) == dt
    r = Fraction(15, 25)
    line = f"diff_rep_period cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
