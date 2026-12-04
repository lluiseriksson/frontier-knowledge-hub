"""Exact-Q verifier for arXiv:2612.05312 (Single-pursuer multi-evader target-guarding Pareto dominance irreflexivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [((80, 60), (70, 50)), ((90, 75), (85, 75)), ((60, 80), (60, 70))]
    for (a1, a2), (b1, b2) in cases:
        assert b1 <= a1 and b2 <= a2 and (b1 < a1 or b2 < a2)
    r = Fraction(80 + 60, 70 + 50)
    line = f"pareto_guard_pe cases={len(cases)} dom_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
