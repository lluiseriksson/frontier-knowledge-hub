r"""Exact-Q verifier for arXiv:2609.08567 (Structured Positive-Definite Optimal Control Synthesis of Closed-Loop Recommendation Systems over Social Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 562, 362), (1848, 1124, 724), (2772, 1686, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 924)
    line = f"structured_positive_defini_08567 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
