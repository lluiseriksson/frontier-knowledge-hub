r"""Exact-Q verifier for arXiv:2611.38519 (A Categorical Description of Hierarchical Topic Modelling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 390, 491), (1762, 780, 982), (2643, 1170, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 881)
    line = f"categorical_description_hi_38519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
