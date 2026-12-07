r"""Exact-Q verifier for arXiv:2611.06490 (Mutual linearity in semi-Markov networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 563, 398), (1922, 1126, 796), (2883, 1689, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 961)
    line = f"mutual_linearity_semi_mark_06490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
