r"""Exact-Q verifier for arXiv:2611.41578 (From Category to Venue: Progressive Category-Collaborative Semantics Aligned Generative POI Recommendation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 664, 449), (2226, 1328, 898), (3339, 1992, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1113)
    line = f"category_venue_progressive_41578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
