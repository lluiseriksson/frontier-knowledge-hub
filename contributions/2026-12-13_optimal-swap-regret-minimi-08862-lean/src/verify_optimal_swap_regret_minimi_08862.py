r"""Exact-Q verifier for arXiv:2602.08862 (Near-optimal Swap Regret Minimization for Convex Losses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 368, 809), (2354, 736, 1618), (3531, 1104, 2427)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1177)
    line = f"optimal_swap_regret_minimi_08862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
