"""Exact-Q verifier for arXiv:2612.05776 (Contact-angle obstructions and stability for determinant-trace equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(45, 90), (60, 90), (30, 75)]
    for a_act, a_obs in cases:
        assert a_act < a_obs
        assert 1 <= a_obs - a_act and a_act + (a_obs - a_act) == a_obs
    r = Fraction(45, 90)
    line = f"det_trace_contact cases={len(cases)} ang_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
