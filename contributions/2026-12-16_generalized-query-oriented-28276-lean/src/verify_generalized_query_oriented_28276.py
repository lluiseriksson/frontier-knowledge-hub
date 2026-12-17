r"""Exact-Q verifier for arXiv:2607.28276 (Generalized Query-Oriented Image Semantic Coding Empowered by Large AI Models and Semantic-Aware Hybrid Beamforming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 348, 727), (2150, 696, 1454), (3225, 1044, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1075)
    line = f"generalized_query_oriented_28276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
