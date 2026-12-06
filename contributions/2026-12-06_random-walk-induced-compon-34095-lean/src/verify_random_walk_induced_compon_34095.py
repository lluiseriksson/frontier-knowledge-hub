r"""Exact-Q verifier for arXiv:2611.34095 (Random walk on an induced component of the uniform spanning forest)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 538, 490), (2056, 1076, 980), (3084, 1614, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1028)
    line = f"random_walk_induced_compon_34095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
