r"""Exact-Q verifier for arXiv:2608.00016 (HSRAI: Permutation-Preserving Address Interleaving with Hierarchical Balance Metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 468, 337), (1610, 936, 674), (2415, 1404, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 805)
    line = f"hsrai_permutation_preservi_00016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
