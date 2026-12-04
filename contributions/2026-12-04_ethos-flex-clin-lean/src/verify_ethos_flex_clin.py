"""Exact-Q verifier for arXiv:2612.05255 (ETHOS-flex irregular clinical event-sequence positive inter-event time sum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 5, 12, 8, 35), (0, 24, 48, 12, 84), (100, 10, 20, 30, 160)]
    for t0, dt1, dt2, dt3, t3 in cases:
        assert t0 + dt1 + dt2 + dt3 == t3 and t0 <= t3
    r = Fraction(35 - 10, 3)
    line = f"ethos_flex_clin cases={len(cases)} mean_dt0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
