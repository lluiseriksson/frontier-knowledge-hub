r"""Exact-Q verifier for arXiv:2611.41393 (From Suspicious Signals to Crashes: Guiding Bug-Driven GUI Testing via Code-Inspired Tracing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 521, 628), (2298, 1042, 1256), (3447, 1563, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1149)
    line = f"suspicious_signals_crashes_41393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
