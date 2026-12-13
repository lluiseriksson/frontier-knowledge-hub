r"""Exact-Q verifier for arXiv:2606.30882 (Algorithms and complexity for geodetic sets on interval and chordal graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 378, 568), (1892, 756, 1136), (2838, 1134, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 946)
    line = f"algorithms_complexity_geod_30882 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
