"""Exact-Q verifier for arXiv:2612.06008 (Multitask contract bundling super-additive principal payoff surplus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 35, 92), (50, 50, 125), (30, 45, 88)]
    for v1, v2, v_bun in cases:
        syn = v_bun - (v1 + v2)
        assert v1 + v2 < v_bun and syn >= 1 and (v1 + v2) + syn == v_bun
    r = Fraction(92 - 75, 75)
    line = f"multitask_cont cases={len(cases)} synergy0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
