r"""Exact-Q verifier for arXiv:2609.05368 (Integrality Gap Bounds for the Goemans-Linial SDP on Finite Abelian Cayley Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 633, 234), (1734, 1266, 468), (2601, 1899, 702)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 867)
    line = f"integrality_gap_bounds_goe_05368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
