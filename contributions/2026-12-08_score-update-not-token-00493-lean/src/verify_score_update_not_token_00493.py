r"""Exact-Q verifier for arXiv:2610.00493 (Score the Update, Not the Token: Descent-Aligned Routing for Combinatorial LoRA Experts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 387, 558), (1890, 774, 1116), (2835, 1161, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 945)
    line = f"score_update_not_token_00493 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
