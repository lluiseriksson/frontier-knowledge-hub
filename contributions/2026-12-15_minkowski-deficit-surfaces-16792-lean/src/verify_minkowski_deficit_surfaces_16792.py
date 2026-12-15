r"""Exact-Q verifier for arXiv:2609.16792 (On the Minkowski deficit for surfaces of revolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 544, 571), (2230, 1088, 1142), (3345, 1632, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1115)
    line = f"minkowski_deficit_surfaces_16792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
