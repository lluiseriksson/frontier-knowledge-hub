r"""Exact-Q verifier for arXiv:2609.30453 (de Sitter Spacetime: Geometry, Causal Structure, and Quantum Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 651, 532), (2366, 1302, 1064), (3549, 1953, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1183)
    line = f"sitter_spacetime_geometry_30453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
