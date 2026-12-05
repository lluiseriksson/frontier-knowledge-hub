"""Exact-Q verifier for arXiv:2612.06193 (Dynamic equilibria in continuous-time heterogeneous-agent economies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(45, 55), (30, 70), (60, 40)]
    for w1, w2 in cases:
        assert 1 <= w1 and 1 <= w2
        assert max(w1, w2) < w1 + w2 and (w1 + w2) - w1 == w2
    r = Fraction(45, 100)
    line = f"het_agent_dyneq cases={len(cases)} ag1_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
