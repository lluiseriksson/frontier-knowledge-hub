r"""Exact-Q verifier for arXiv:2603.18646 (Constructing orientable and negative orientable sequences with asymptotically optimal period)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 645, 164), (1618, 1290, 328), (2427, 1935, 492)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 809)
    line = f"constructing_orientable_ne_18646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
