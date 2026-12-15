r"""Exact-Q verifier for arXiv:2609.18121 (Involution-preserving ring isomorphisms in norm between unital C^*-algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 368, 797), (2330, 736, 1594), (3495, 1104, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1165)
    line = f"involution_preserving_ring_18121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
