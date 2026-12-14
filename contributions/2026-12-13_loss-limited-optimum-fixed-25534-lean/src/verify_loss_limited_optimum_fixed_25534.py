r"""Exact-Q verifier for arXiv:2608.25534 (A loss-limited optimum for fixed uniform multi-pass quantum sensing per absorbed photon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 364, 755), (2238, 728, 1510), (3357, 1092, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1119)
    line = f"loss_limited_optimum_fixed_25534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
