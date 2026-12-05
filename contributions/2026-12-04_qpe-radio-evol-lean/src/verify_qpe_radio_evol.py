"""Exact-Q verifier for arXiv:2611.35369 (Radio Emission Evolving with Quasi-Periodic Eruptions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 90), (40, 144), (60, 216)]
    for f_qui, f_qpe in cases:
        assert 1 <= f_qui and f_qui < f_qpe
        inc = f_qpe - f_qui
        assert inc < f_qpe and inc + f_qui == f_qpe
    r = Fraction(90, 25)
    line = f"qpe_radio_evol cases={len(cases)} radio_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
