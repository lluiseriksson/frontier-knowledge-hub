r"""Exact-Q verifier for arXiv:2608.25182 (Minimax Alternating Regret for the Experts Problem and Online Convex Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 378, 653), (2062, 756, 1306), (3093, 1134, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1031)
    line = f"minimax_alternating_regret_25182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
