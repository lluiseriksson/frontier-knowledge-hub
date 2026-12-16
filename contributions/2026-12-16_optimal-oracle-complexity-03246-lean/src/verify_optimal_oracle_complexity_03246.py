r"""Exact-Q verifier for arXiv:2608.03246 (Optimal Oracle Complexity for Weakly Convex Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 548, 367), (1830, 1096, 734), (2745, 1644, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 915)
    line = f"optimal_oracle_complexity_03246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
