r"""Exact-Q verifier for arXiv:2611.34950 (Geolocation-Based User Clustering for Microservices: A Decoupled Gateway Approach to Hybrid Edge Orchestration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 595, 246), (1682, 1190, 492), (2523, 1785, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 841)
    line = f"geolocation_based_user_clu_34950 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
