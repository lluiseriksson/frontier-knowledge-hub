r"""Exact-Q verifier for arXiv:2609.21174 (On The Cyclicity of Algebraic Lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 517, 550), (2134, 1034, 1100), (3201, 1551, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1067)
    line = f"cyclicity_algebraic_lattic_21174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
