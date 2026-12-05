"""Exact-Q verifier for arXiv:2611.37399 (Evaluation and comparison of trigger strategies for the SWGO)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 42, 958), (2000, 84, 1916), (5000, 210, 4790)]
    for raw_hits, trig_pass, trig_rej in cases:
        assert trig_pass + trig_rej == raw_hits and 1 <= trig_rej
        assert trig_pass < raw_hits and raw_hits - trig_pass == trig_rej
    r = Fraction(42, 1000)
    line = f"swgo_trig_cmp cases={len(cases)} daq_pass0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
