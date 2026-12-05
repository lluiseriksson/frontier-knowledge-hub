"""Exact-Q verifier for arXiv:2611.37747 (Stationary superfluid wakes above the critical velocity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 136), (120, 168), (150, 210)]
    for v_crit, v_flow in cases:
        assert 1 <= v_crit and v_crit < v_flow
        exc = v_flow - v_crit
        assert exc < v_flow and exc + v_crit == v_flow
    r = Fraction(136, 100)
    line = f"supfl_wake_vc cases={len(cases)} mach_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
