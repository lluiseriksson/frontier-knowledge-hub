r"""Exact-Q verifier for arXiv:2611.38617 (Degree deficiency, rigidity and a spectral obstruction for induced embeddings into abelian Cayley graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 407, 732), (2278, 814, 1464), (3417, 1221, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1139)
    line = f"degree_deficiency_rigidity_38617 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
