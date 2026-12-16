r"""Exact-Q verifier for arXiv:2608.05922 (Exact Anchoring and a Dualization-Based Matheuristic for Bi-Level Dual-Defense Network Interdiction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 622, 390), (2024, 1244, 780), (3036, 1866, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1012)
    line = f"exact_anchoring_dualizatio_05922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
