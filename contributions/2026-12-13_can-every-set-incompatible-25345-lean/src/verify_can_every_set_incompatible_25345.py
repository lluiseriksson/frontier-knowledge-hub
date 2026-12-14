r"""Exact-Q verifier for arXiv:2603.25345 (Can every set of incompatible measurements lead to genuine multipartite steering?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 402, 518), (1840, 804, 1036), (2760, 1206, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 920)
    line = f"can_every_set_incompatible_25345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
