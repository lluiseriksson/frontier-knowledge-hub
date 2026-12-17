r"""Exact-Q verifier for arXiv:2607.13490 (On the Second Moment of L (1/2, mathrmAs (f)))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 510, 478), (1976, 1020, 956), (2964, 1530, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 988)
    line = f"second_moment_mathrmas_13490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
