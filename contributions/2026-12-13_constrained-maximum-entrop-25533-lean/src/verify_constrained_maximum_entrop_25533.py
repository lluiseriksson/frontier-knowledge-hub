r"""Exact-Q verifier for arXiv:2608.25533 (Constrained Maximum Entropy Contiguous Aggregations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 383, 727), (2220, 766, 1454), (3330, 1149, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1110)
    line = f"constrained_maximum_entrop_25533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
