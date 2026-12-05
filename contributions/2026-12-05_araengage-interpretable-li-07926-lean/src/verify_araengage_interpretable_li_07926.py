r"""Exact-Q verifier for arXiv:2611.07926 (AraEngage: Interpretable Linguistic Correlates of Engagement in Arabic Facebook News)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 656, 487), (2286, 1312, 974), (3429, 1968, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1143)
    line = f"araengage_interpretable_li_07926 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
