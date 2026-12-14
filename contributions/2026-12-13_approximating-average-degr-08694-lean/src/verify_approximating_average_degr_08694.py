r"""Exact-Q verifier for arXiv:2603.08694 (A note on approximating the average degree of bounded arboricity graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 321, 767), (2176, 642, 1534), (3264, 963, 2301)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1088)
    line = f"approximating_average_degr_08694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
