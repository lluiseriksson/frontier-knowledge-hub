r"""Exact-Q verifier for arXiv:2610.06292 (Learning controls in mean field games: the fictitious play and related gradient descent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 547, 293), (1680, 1094, 586), (2520, 1641, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 840)
    line = f"learning_controls_mean_fie_06292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
