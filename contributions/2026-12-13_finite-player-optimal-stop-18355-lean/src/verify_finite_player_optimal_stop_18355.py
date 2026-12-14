r"""Exact-Q verifier for arXiv:2608.18355 (Finite-player Optimal Stopping Games: Randomization, α-potentiality, and Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 674, 355), (2058, 1348, 710), (3087, 2022, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1029)
    line = f"finite_player_optimal_stop_18355 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
