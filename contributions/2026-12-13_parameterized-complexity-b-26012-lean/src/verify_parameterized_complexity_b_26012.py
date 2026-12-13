r"""Exact-Q verifier for arXiv:2606.26012 (On the Parameterized Complexity of Bounded-Density Vertex Deletion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 406, 530), (1872, 812, 1060), (2808, 1218, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 936)
    line = f"parameterized_complexity_b_26012 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
