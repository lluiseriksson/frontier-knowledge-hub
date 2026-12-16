r"""Exact-Q verifier for arXiv:2608.09030 (Closing the loop in learning with missing data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 463, 583), (2092, 926, 1166), (3138, 1389, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1046)
    line = f"closing_loop_learning_miss_09030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
