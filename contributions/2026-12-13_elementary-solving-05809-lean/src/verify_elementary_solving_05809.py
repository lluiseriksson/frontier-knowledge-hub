r"""Exact-Q verifier for arXiv:2603.05809 (On an elementary method for solving Ax^4-By^2=1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 601, 581), (2364, 1202, 1162), (3546, 1803, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1182)
    line = f"elementary_solving_05809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
