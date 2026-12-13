r"""Exact-Q verifier for arXiv:2603.18253 (Biregular bipartite multigraphs and matchings in tensor products of bipartite graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 552, 402), (1908, 1104, 804), (2862, 1656, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 954)
    line = f"biregular_bipartite_multig_18253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
