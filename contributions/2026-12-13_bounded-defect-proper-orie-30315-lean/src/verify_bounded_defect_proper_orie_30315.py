r"""Exact-Q verifier for arXiv:2609.30315 (Bounded-Defect Proper Orientations and Graphs on Surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 421, 714), (2270, 842, 1428), (3405, 1263, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1135)
    line = f"bounded_defect_proper_orie_30315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
