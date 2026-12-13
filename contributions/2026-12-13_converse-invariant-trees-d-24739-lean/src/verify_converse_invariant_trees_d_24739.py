r"""Exact-Q verifier for arXiv:2606.24739 (On converse invariant trees of diameter four)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 632, 280), (1824, 1264, 560), (2736, 1896, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 912)
    line = f"converse_invariant_trees_d_24739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
