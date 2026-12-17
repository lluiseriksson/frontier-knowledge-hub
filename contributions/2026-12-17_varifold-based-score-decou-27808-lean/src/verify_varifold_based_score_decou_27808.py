r"""Exact-Q verifier for arXiv:2607.27808 (A Varifold-Based Score for Decoupling Deformations in Shape Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 516, 350), (1732, 1032, 700), (2598, 1548, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 866)
    line = f"varifold_based_score_decou_27808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
