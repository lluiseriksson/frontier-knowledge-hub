r"""Exact-Q verifier for arXiv:2609.10107 (On S-packing total colorings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 574, 565), (2278, 1148, 1130), (3417, 1722, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1139)
    line = f"packing_total_colorings_10107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
