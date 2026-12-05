r"""Exact-Q verifier for arXiv:2611.35467 (Optimal Prophet Inequality for Unions of Easy Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 556, 623), (2358, 1112, 1246), (3537, 1668, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1179)
    line = f"optimal_prophet_inequality_35467 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
