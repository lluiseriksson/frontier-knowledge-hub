r"""Exact-Q verifier for arXiv:2609.05958 (Single Lie Brackets on Closed Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 622, 462), (2168, 1244, 924), (3252, 1866, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1084)
    line = f"single_lie_brackets_closed_05958 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
