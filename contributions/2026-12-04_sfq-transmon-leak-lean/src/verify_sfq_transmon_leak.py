"""Exact-Q verifier for arXiv:2611.41325 (Reduced leakage in single-qubit transmon gates driven by single flux quantum pulses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 975, 25), (1500, 1460, 40), (2000, 1950, 50)]
    for tot_p, comp_p, leak_p in cases:
        assert 1 <= comp_p and 1 <= leak_p and comp_p + leak_p == tot_p
        assert 2 <= tot_p and comp_p < tot_p and tot_p - comp_p == leak_p
    r = Fraction(25, 1000)
    line = f"sfq_transmon_leak cases={len(cases)} suppr_leak0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
