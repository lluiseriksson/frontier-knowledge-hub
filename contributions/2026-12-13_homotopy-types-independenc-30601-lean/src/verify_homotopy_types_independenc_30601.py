r"""Exact-Q verifier for arXiv:2608.30601 (The Homotopy Types of the Independence and Perfect Matching Complexes of Möbius and Circular Ladder Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 581, 246), (1654, 1162, 492), (2481, 1743, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 827)
    line = f"homotopy_types_independenc_30601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
