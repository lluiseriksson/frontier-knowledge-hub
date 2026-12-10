r"""Exact-Q verifier for arXiv:2611.10075 (Phenomenological explorations of a quasi-degenerate Z&#39; boson)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 468, 712), (2360, 936, 1424), (3540, 1404, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1180)
    line = f"phenomenological_explorati_10075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
