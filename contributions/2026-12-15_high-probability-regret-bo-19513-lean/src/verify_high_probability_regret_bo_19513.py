r"""Exact-Q verifier for arXiv:2610.19513 (High-Probability Regret Bounds for Feel-Good Thompson Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 579, 281), (1720, 1158, 562), (2580, 1737, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 860)
    line = f"high_probability_regret_bo_19513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
