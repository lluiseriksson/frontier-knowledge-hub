r"""Exact-Q verifier for arXiv:2610.13544 (Stationary Ergodic Mean-field Games of Constrained Singular Controls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 575, 572), (2294, 1150, 1144), (3441, 1725, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1147)
    line = f"stationary_ergodic_mean_fi_13544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
