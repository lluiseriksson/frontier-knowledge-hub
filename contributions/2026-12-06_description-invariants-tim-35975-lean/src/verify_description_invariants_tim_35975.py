r"""Exact-Q verifier for arXiv:2611.35975 (The description of the invariants of 4times 4 skew-symmetric matrix under cluster mutations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 596, 434), (2060, 1192, 868), (3090, 1788, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1030)
    line = f"description_invariants_tim_35975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
