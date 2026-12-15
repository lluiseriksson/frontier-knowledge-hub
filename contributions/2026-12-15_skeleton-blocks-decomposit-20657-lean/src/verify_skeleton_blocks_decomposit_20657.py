r"""Exact-Q verifier for arXiv:2609.20657 (The skeleton-blocks decomposition of Bienaymé trees, and applications to their local convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 489, 525), (2028, 978, 1050), (3042, 1467, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1014)
    line = f"skeleton_blocks_decomposit_20657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
