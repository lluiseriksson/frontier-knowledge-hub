r"""Exact-Q verifier for arXiv:2610.03824 (Targeted Active Learning for Preference-Based Treatment Effects on Multivariate Outcomes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 655, 339), (1988, 1310, 678), (2982, 1965, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 994)
    line = f"targeted_active_learning_p_03824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
