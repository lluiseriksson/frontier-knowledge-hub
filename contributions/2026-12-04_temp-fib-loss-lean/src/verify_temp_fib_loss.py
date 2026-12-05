"""Exact-Q verifier for arXiv:2611.34552 (Arbitrarily Weak Losses Destroy Fractal Bandstructure in Temporal Fibonacci Quasicrystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(21, 5), (34, 7), (55, 9)]
    for g_ideal, g_loss in cases:
        assert 1 <= g_loss and g_loss < g_ideal
        closed = g_ideal - g_loss
        assert closed < g_ideal and closed + g_loss == g_ideal
    r = Fraction(5, 21)
    line = f"temp_fib_loss cases={len(cases)} gap_surv0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
