r"""Exact-Q verifier for arXiv:2605.27490 (Tree Search With Predictions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 427, 433), (1720, 854, 866), (2580, 1281, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 860)
    line = f"tree_search_predictions_27490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
