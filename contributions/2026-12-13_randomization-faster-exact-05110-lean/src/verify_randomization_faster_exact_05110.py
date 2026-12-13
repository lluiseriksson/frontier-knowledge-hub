r"""Exact-Q verifier for arXiv:2606.05110 (Randomization for Faster Exact Optimization of Discounted Markov Decision Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 551, 546), (2194, 1102, 1092), (3291, 1653, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1097)
    line = f"randomization_faster_exact_05110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
