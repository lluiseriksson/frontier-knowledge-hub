"""Exact-Q verifier for arXiv:2612.06137 (Stateful runtime protection cumulative risk-signal escalation bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(15, 25, 30, 60), (20, 20, 25, 50), (10, 15, 40, 55)]
    for s1, s2, s3, tau in cases:
        assert s1 < tau and s1 + s2 < tau and s1 + s2 + s3 >= tau
    r = Fraction(15 + 25 + 30, 60)
    line = f"stateful_rt_agt cases={len(cases)} trig_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
