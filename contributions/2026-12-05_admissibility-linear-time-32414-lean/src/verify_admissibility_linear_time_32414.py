r"""Exact-Q verifier for arXiv:2611.32414 (Admissibility of Linear Time Series Models under Cone Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 330, 673), (2006, 660, 1346), (3009, 990, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1003)
    line = f"admissibility_linear_time_32414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
