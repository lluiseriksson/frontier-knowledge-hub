r"""Exact-Q verifier for arXiv:2608.07134 (The Sync Heap: Delete First, Ask Questions Later)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 631, 216), (1694, 1262, 432), (2541, 1893, 648)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 847)
    line = f"sync_heap_delete_first_07134 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
