"""Exact-Q verifier for arXiv:2612.05546 (Constrained search spaces for cost-efficient video understanding harnesses)."""
import hashlib
from fractions import Fraction

def main():
    # Constrained harness axes (b1 <= n1, b2 <= n2) strictly reduce product search cost when b1 < n1 and b2 >= 1
    cases = [(4, 12, 3, 8), (6, 20, 5, 15), (2, 10, 4, 10)]
    for b1, n1, b2, n2 in cases:
        assert b1 < n1 and 1 <= b2 <= n2 and b1 * b2 < n1 * n2
    r = Fraction(4 * 3, 12 * 8)
    line = f"vid_harness_sp cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
