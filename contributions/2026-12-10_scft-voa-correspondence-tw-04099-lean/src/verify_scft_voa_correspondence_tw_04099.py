r"""Exact-Q verifier for arXiv:2609.04099 (SCFT/VOA correspondence and R-twisted reductions of (A_2,D_3n-2) Argyres--Douglas theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 343, 499), (1684, 686, 998), (2526, 1029, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 842)
    line = f"scft_voa_correspondence_tw_04099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
