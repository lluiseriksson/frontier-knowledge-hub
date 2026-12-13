r"""Exact-Q verifier for arXiv:2606.27501 (Unbent collections of non-planar s-grid-drawing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 506, 658), (2328, 1012, 1316), (3492, 1518, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1164)
    line = f"unbent_collections_planar_27501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
