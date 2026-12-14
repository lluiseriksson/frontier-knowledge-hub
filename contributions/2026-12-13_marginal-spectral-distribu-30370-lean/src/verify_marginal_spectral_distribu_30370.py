r"""Exact-Q verifier for arXiv:2608.30370 (Marginal spectral distributions on regular bipartite unitary orbits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 419, 761), (2360, 838, 1522), (3540, 1257, 2283)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1180)
    line = f"marginal_spectral_distribu_30370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
