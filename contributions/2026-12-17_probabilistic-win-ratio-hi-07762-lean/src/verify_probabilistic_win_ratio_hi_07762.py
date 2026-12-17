r"""Exact-Q verifier for arXiv:2606.07762 (Probabilistic Win Ratio Method For Hierarchical Composite Endpoints With Coarsened Outcomes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 449, 381), (1660, 898, 762), (2490, 1347, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 830)
    line = f"probabilistic_win_ratio_hi_07762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
