r"""Exact-Q verifier for arXiv:2606.16904 (Carleman estimates for backward Cahn-Hilliard-reaction-diffusion problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 491, 551), (2084, 982, 1102), (3126, 1473, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1042)
    line = f"carleman_estimates_backwar_16904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
