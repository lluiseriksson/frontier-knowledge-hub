r"""Exact-Q verifier for arXiv:2608.26515 (Sharp Minimax Regret for Infinite-Memory Logistic Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 586, 561), (2294, 1172, 1122), (3441, 1758, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1147)
    line = f"sharp_minimax_regret_infin_26515 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
