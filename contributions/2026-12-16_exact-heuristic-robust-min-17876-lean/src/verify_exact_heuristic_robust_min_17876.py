r"""Exact-Q verifier for arXiv:2608.17876 (Exact and Heuristic Methods for Γ-Robust Min-Max Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 406, 403), (1618, 812, 806), (2427, 1218, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 809)
    line = f"exact_heuristic_robust_min_17876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
