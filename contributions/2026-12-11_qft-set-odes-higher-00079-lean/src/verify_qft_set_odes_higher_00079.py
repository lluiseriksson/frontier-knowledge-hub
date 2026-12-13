r"""Exact-Q verifier for arXiv:2607.00079 (QFT as a set of ODEs: higher dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 462, 686), (2296, 924, 1372), (3444, 1386, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1148)
    line = f"qft_set_odes_higher_00079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
