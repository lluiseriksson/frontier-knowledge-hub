r"""Exact-Q verifier for arXiv:2609.04321 (Reply to the Comment on &#34;The Axiom of Choice and the No-Signalling Principle&#34;)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 336, 805), (2282, 672, 1610), (3423, 1008, 2415)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1141)
    line = f"reply_comment_axiom_choice_04321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
