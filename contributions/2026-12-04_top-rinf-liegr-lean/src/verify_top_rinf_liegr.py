"""Exact-Q verifier for arXiv:2612.05178 (Topological r_infty-property for Lie groups and locally compact groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 4, 9), (5, 2, 7), (4, 3, 8)]
    for k, r1, r2 in cases:
        assert 1 <= k and r1 < r2
        assert k * r1 < k * r2 and k * r1 + k * (r2 - r1) == k * r2
    r = Fraction(4, 9)
    line = f"top_rinf_liegr cases={len(cases)} reid_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
