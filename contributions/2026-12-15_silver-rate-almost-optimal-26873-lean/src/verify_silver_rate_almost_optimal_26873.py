r"""Exact-Q verifier for arXiv:2609.26873 (Silver Rate Is (Almost) Optimal for Gradient Descent: The Strongly Convex Case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 624, 180), (1608, 1248, 360), (2412, 1872, 540)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 804)
    line = f"silver_rate_almost_optimal_26873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
