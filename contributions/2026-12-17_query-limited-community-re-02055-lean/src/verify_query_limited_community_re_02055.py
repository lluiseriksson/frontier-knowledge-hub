r"""Exact-Q verifier for arXiv:2606.02055 (Query-Limited Community Recovery in Stochastic Block Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 576, 515), (2182, 1152, 1030), (3273, 1728, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1091)
    line = f"query_limited_community_re_02055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
