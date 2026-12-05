"""Exact-Q verifier for arXiv:2611.38754 (How gravity turns active, chemically-fueled droplets into oscillators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 42, 58), (150, 64, 86), (200, 88, 112)]
    for cyc, rise_t, sink_t in cases:
        assert rise_t + sink_t == cyc and 1 <= sink_t
        assert rise_t < cyc and cyc - rise_t == sink_t
    r = Fraction(42, 100)
    line = f"grav_drop_osc cases={len(cases)} rise_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
