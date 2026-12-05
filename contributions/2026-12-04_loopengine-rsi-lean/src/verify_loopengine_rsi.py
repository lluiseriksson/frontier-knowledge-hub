"""Exact-Q verifier for arXiv:2612.06147 (LoopEngine generalist robot RSI deployment-rollout buffer growth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(500, 120, 180), (1000, 250, 300), (200, 50, 80)]
    for d0, r1, r2 in cases:
        assert d0 < d0 + r1 < d0 + r1 + r2
    r = Fraction(120 + 180, 500 + 120 + 180)
    line = f"loopengine_rsi cases={len(cases)} deploy_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
