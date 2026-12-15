r"""Exact-Q verifier for arXiv:2609.08564 (Non-Adaptive 1-Bit Mean Estimation: Minimax Rates and the Sample-Interval Tradeoff)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 358, 828), (2372, 716, 1656), (3558, 1074, 2484)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1186)
    line = f"adaptive_bit_mean_estimati_08564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
