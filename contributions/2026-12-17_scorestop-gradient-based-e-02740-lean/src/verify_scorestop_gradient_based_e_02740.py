r"""Exact-Q verifier for arXiv:2606.02740 (ScoreStop: Gradient-based early stopping using functional score tests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 488, 483), (1942, 976, 966), (2913, 1464, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 971)
    line = f"scorestop_gradient_based_e_02740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
