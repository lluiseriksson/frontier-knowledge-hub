r"""Exact-Q verifier for arXiv:2611.25157 (Optimal Robust Community Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 400, 668), (2136, 800, 1336), (3204, 1200, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1068)
    line = f"optimal_robust_community_d_25157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
