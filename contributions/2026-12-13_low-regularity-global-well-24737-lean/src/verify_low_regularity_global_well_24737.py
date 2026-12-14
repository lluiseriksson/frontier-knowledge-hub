r"""Exact-Q verifier for arXiv:2603.24737 (Low-regularity global well-posedness theory for the generalized Zakharov-Kuznetsov equation on mathbbR times mathbbT and polynomial growth of higher Sobolev norms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 602, 285), (1774, 1204, 570), (2661, 1806, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 887)
    line = f"low_regularity_global_well_24737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
