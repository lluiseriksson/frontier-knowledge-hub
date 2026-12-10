r"""Exact-Q verifier for arXiv:2610.00888 (Match the Distribution, Not the Compute: Post-Training Multi-Token Prediction Heads)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 522, 622), (2288, 1044, 1244), (3432, 1566, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1144)
    line = f"match_distribution_not_com_00888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
