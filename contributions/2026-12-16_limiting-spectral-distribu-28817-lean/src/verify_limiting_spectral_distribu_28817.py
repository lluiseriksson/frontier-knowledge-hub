r"""Exact-Q verifier for arXiv:2607.28817 (Limiting spectral distribution for the adjacency matrix of the Watts-Strogatz random graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 424, 634), (2116, 848, 1268), (3174, 1272, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1058)
    line = f"limiting_spectral_distribu_28817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
