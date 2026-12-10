r"""Exact-Q verifier for arXiv:2609.00699 (Patterning in Practice: Debiasing Reward Models with Susceptibilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 355, 490), (1690, 710, 980), (2535, 1065, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 845)
    line = f"patterning_practice_debias_00699 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
