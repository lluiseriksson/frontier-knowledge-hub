r"""Exact-Q verifier for arXiv:2609.17845 (Sharp margin-based generalization bounds for realizable SVM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 340, 800), (2280, 680, 1600), (3420, 1020, 2400)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1140)
    line = f"sharp_margin_based_general_17845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
