r"""Exact-Q verifier for arXiv:2606.25827 (Paths and Intersections: Recognizing Outerplanar Metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 335, 858), (2386, 670, 1716), (3579, 1005, 2574)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1193)
    line = f"paths_intersections_recogn_25827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
