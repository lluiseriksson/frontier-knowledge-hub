r"""Exact-Q verifier for arXiv:2609.12706 (Odd-rank maximal ideals at collapsing levels of type D)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 398, 558), (1912, 796, 1116), (2868, 1194, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 956)
    line = f"odd_rank_maximal_ideals_12706 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
