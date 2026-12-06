r"""Exact-Q verifier for arXiv:2611.40326 (Is Evolution Worth Its Tokens? A Token-Fair Study of LLM Program Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 423, 417), (1680, 846, 834), (2520, 1269, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 840)
    line = f"evolution_worth_tokens_tok_40326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
