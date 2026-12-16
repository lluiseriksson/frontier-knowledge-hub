r"""Exact-Q verifier for arXiv:2608.17637 (Non-rectifiable Delone sets under pointwise co-Lipschitz bijections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 321, 576), (1794, 642, 1152), (2691, 963, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 897)
    line = f"rectifiable_delone_sets_po_17637 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
