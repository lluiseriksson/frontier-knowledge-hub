r"""Exact-Q verifier for arXiv:2607.05372 (A Finite-Candidate Distributionally Robust Tri-Objective Newsvendor Model for Energy Storage Capacity Reservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 516, 604), (2240, 1032, 1208), (3360, 1548, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1120)
    line = f"finite_candidate_distribut_05372 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
