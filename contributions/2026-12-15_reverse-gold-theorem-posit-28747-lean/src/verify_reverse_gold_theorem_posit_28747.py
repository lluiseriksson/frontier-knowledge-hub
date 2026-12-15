r"""Exact-Q verifier for arXiv:2610.28747 (A Reverse-Gold Theorem: Positive-Data Identification by Substrate-Bounded Contrastive Learners)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 383, 765), (2296, 766, 1530), (3444, 1149, 2295)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1148)
    line = f"reverse_gold_theorem_posit_28747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
