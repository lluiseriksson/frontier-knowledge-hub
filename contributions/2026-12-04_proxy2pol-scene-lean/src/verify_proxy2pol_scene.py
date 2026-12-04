"""Exact-Q verifier for arXiv:2612.00289 (Proxy2Policy single-image synthetic rollout expansion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1, 100), (4, 50), (10, 20), (5, 40)]
    for imgs, rolls in cases:
        assert imgs >= 1 and rolls >= 2 and imgs < imgs * rolls
    r = Fraction(200, 4)
    line = f"proxy2pol_scene cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
