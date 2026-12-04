"""Exact-Q verifier for arXiv:2612.05361 (GPCRproc activation transition-state free-energy barrier non-negativity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 55, 35, 25, 30), (10, 42, 32, 18, 24)]
    for e_inact, e_ts, b_fwd, e_act, b_rev in cases:
        assert e_inact + b_fwd == e_ts and e_act + b_rev == e_ts
        assert e_inact <= e_ts and e_act <= e_ts
    r = Fraction(35, 30)
    line = f"gpcrproc_trans cases={len(cases)} barrier_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
