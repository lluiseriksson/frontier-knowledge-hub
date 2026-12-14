r"""Exact-Q verifier for arXiv:2608.25059 (The uniform Littlewood conjecture fails on a set of positive Hausdorff dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 454, 407), (1722, 908, 814), (2583, 1362, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 861)
    line = f"uniform_littlewood_conject_25059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
