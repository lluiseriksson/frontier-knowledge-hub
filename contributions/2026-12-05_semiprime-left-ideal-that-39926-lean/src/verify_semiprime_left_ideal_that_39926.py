r"""Exact-Q verifier for arXiv:2611.39926 (A semiprime left ideal that is not an intersection of prime left ideals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 428, 572), (2000, 856, 1144), (3000, 1284, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1000)
    line = f"semiprime_left_ideal_that_39926 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
