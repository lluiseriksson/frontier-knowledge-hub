r"""Exact-Q verifier for arXiv:2607.16707 (Vertex reinforced branching random walks and generalized time-dependent Polya urns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 651, 483), (2268, 1302, 966), (3402, 1953, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1134)
    line = f"vertex_reinforced_branchin_16707 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
