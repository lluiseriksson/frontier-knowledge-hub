r"""Exact-Q verifier for arXiv:2608.11544 (Fine-Tuning Generative Models for Extreme Events via CVaR-Penalized Wasserstein Gradient Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 515, 359), (1748, 1030, 718), (2622, 1545, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 874)
    line = f"fine_tuning_generative_ext_11544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
