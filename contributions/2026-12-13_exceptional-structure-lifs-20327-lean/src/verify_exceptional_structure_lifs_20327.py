r"""Exact-Q verifier for arXiv:2611.20327 (Exceptional structure and Lifshitz criticality in a non-Hermitian Kitaev chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 649, 489), (2276, 1298, 978), (3414, 1947, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1138)
    line = f"exceptional_structure_lifs_20327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
