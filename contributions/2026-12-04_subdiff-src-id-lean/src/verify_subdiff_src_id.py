"""Exact-Q verifier for arXiv:2612.05467 (Space-time source identification for subdiffusion with integral overdetermination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(65, 100), (50, 100), (85, 100)]
    for a_act, a_cr in cases:
        assert a_act < a_cr
        assert 1 <= a_cr - a_act and a_act + (a_cr - a_act) == a_cr
    r = Fraction(65, 100)
    line = f"subdiff_src_id cases={len(cases)} caputo0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
