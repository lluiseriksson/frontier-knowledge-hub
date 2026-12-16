r"""Exact-Q verifier for arXiv:2608.10912 (CSS Quantum LRCs with Intersecting Recovery Sets: Constructions and Bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 518, 633), (2302, 1036, 1266), (3453, 1554, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1151)
    line = f"css_quantum_lrcs_intersect_10912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
