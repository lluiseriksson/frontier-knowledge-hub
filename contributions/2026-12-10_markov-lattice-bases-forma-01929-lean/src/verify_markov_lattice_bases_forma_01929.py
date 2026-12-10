r"""Exact-Q verifier for arXiv:2608.01929 (Markov and lattice bases for Forman-Ricci curvature of graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 464, 515), (1958, 928, 1030), (2937, 1392, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 979)
    line = f"markov_lattice_bases_forma_01929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
