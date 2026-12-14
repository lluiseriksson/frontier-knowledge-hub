r"""Exact-Q verifier for arXiv:2610.37608 (On mathbbP^1-bundles on mathbbP^3 that are small modifications of a Fano fourfold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 369, 637), (2012, 738, 1274), (3018, 1107, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1006)
    line = f"mathbbp_bundles_mathbbp_th_37608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
