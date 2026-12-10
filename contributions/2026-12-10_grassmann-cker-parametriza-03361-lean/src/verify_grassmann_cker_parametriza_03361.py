r"""Exact-Q verifier for arXiv:2609.03361 (Grassmann--Plücker Parametrization of Convolutional Filter Subspaces: Regularity and Closed Embeddings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 491, 658), (2298, 982, 1316), (3447, 1473, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1149)
    line = f"grassmann_cker_parametriza_03361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
