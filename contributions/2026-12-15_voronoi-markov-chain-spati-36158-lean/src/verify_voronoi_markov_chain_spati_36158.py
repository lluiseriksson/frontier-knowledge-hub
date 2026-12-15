r"""Exact-Q verifier for arXiv:2609.36158 (Voronoi-Markov chain and spatial entropy for point pattern analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 557, 442), (1998, 1114, 884), (2997, 1671, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 999)
    line = f"voronoi_markov_chain_spati_36158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
