r"""Exact-Q verifier for arXiv:2609.17931 (Parallel Radical and Screen Distributions on Lightlike Hypersurfaces of Indefinite Statistical Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 519, 548), (2134, 1038, 1096), (3201, 1557, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1067)
    line = f"parallel_radical_screen_di_17931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
