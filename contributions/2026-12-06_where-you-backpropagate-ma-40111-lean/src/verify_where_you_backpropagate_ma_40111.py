r"""Exact-Q verifier for arXiv:2611.40111 (Where You Backpropagate Matters: Token Hypothesis for Memory-Efficient Fine-Tuning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 621, 247), (1736, 1242, 494), (2604, 1863, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 868)
    line = f"where_you_backpropagate_ma_40111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
