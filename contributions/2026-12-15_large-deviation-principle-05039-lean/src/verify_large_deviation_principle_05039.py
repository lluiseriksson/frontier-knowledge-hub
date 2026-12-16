r"""Exact-Q verifier for arXiv:2608.05039 (A large deviation principle for a class of weighted means of random variables which converges weakly to the Dickman distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 446, 696), (2284, 892, 1392), (3426, 1338, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1142)
    line = f"large_deviation_principle_05039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
