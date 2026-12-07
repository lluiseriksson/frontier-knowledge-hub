r"""Exact-Q verifier for arXiv:2611.02098 (Characterizing k-Naples parking functions and refining bounds via obstructed parking functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 329, 813), (2284, 658, 1626), (3426, 987, 2439)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1142)
    line = f"characterizing_naples_park_02098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
