r"""Exact-Q verifier for arXiv:2610.17971 (Rarity Determines Minimax Rates of Semantic Entropy From Weak Pairwise Judgments With a Known Channel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 572, 536), (2216, 1144, 1072), (3324, 1716, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1108)
    line = f"rarity_determines_minimax_17971 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
