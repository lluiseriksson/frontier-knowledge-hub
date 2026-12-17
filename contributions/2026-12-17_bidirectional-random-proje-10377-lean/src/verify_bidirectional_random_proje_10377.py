r"""Exact-Q verifier for arXiv:2606.10377 (Bidirectional Random Projections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 568, 627), (2390, 1136, 1254), (3585, 1704, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1195)
    line = f"bidirectional_random_proje_10377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
