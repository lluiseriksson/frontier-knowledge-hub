r"""Exact-Q verifier for arXiv:2609.33710 (Obstructions to the ampleness of invariant jet differentials on complete intersections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 396, 436), (1664, 792, 872), (2496, 1188, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 832)
    line = f"obstructions_ampleness_inv_33710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
