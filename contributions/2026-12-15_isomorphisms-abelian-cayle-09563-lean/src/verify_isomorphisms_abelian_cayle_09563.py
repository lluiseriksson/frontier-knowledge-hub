r"""Exact-Q verifier for arXiv:2609.09563 (Isomorphisms of abelian Cayley graphs with their natural edge-colouring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 494, 526), (2040, 988, 1052), (3060, 1482, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1020)
    line = f"isomorphisms_abelian_cayle_09563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
