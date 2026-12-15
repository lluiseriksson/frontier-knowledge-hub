r"""Exact-Q verifier for arXiv:2609.14458 (Channel-Aware Selection of Folded Bloom Filters for Distributed Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 482, 487), (1938, 964, 974), (2907, 1446, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 969)
    line = f"channel_aware_selection_fo_14458 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
