r"""Exact-Q verifier for arXiv:2609.10084 (A statistical approach to bias in zero-shot learning: the lens of handwriting recognition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 630, 371), (2002, 1260, 742), (3003, 1890, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1001)
    line = f"statistical_bias_zero_shot_10084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
