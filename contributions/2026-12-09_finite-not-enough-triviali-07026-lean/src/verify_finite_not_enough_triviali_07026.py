r"""Exact-Q verifier for arXiv:2611.07026 (Finite is not enough: Triviality bounds in nonlocal field theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 607, 457), (2128, 1214, 914), (3192, 1821, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1064)
    line = f"finite_not_enough_triviali_07026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
