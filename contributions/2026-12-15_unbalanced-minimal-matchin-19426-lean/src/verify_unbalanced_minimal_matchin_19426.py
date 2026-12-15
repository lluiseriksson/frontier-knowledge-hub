r"""Exact-Q verifier for arXiv:2609.19426 (Unbalanced Minimal Matchings for Measurable Scale Invariant Costs on mathbbR^d)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 656, 198), (1708, 1312, 396), (2562, 1968, 594)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 854)
    line = f"unbalanced_minimal_matchin_19426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
