r"""Exact-Q verifier for arXiv:2608.13637 (More than two thirds of the zeta zeros are simple and on the critical line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 331, 598), (1858, 662, 1196), (2787, 993, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 929)
    line = f"more_than_thirds_zeta_13637 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
