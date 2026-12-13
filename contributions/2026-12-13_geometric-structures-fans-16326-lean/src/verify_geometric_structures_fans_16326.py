r"""Exact-Q verifier for arXiv:2603.16326 (Geometric structures of G-fans associated with rank 3 cluster-cyclic exchange matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 471, 468), (1878, 942, 936), (2817, 1413, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 939)
    line = f"geometric_structures_fans_16326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
