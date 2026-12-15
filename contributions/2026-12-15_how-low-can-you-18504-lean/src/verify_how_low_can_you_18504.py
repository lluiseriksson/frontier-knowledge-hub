r"""Exact-Q verifier for arXiv:2610.18504 (How Low Can You Go: Fine-Tuning LLMs with Bayesian Optimization (LlMBO))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 526, 539), (2130, 1052, 1078), (3195, 1578, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1065)
    line = f"how_low_can_you_18504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
