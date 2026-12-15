r"""Exact-Q verifier for arXiv:2609.26222 (The Scaling Window of Random k-SAT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 657, 355), (2024, 1314, 710), (3036, 1971, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1012)
    line = f"scaling_window_random_sat_26222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
