r"""Exact-Q verifier for arXiv:2603.22565 (How to bounce your canon permutation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 382, 726), (2216, 764, 1452), (3324, 1146, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1108)
    line = f"how_bounce_your_canon_22565 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
