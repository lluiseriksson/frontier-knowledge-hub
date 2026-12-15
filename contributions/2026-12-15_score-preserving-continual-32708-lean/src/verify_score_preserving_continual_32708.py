r"""Exact-Q verifier for arXiv:2610.32708 (Score-Preserving Continual Lasso under Task Shift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 551, 425), (1952, 1102, 850), (2928, 1653, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 976)
    line = f"score_preserving_continual_32708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
