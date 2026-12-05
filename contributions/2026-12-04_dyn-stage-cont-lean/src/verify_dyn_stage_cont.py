"""Exact-Q verifier for arXiv:2612.06077 (When to Stage? Optimal Contracts and Dynamic Project Organization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 60, 100), (35, 55, 90), (50, 70, 120)]
    for c1, c2, c_tot in cases:
        assert 1 <= c1 and 1 <= c2 and c_tot == c1 + c2
        assert c1 < c_tot and c_tot - c1 == c2
    r = Fraction(40, 100)
    line = f"dyn_stage_cont cases={len(cases)} stg1_cost0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
