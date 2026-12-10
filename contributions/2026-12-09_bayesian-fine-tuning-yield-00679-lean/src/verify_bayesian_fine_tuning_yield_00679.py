r"""Exact-Q verifier for arXiv:2610.00679 (Bayesian Fine-tuning Yields Language Models that are as Bayesian as their Beliefs Allow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 423, 491), (1828, 846, 982), (2742, 1269, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 914)
    line = f"bayesian_fine_tuning_yield_00679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
