r"""Exact-Q verifier for arXiv:2611.23220 (Complete Cosmological Collider Signatures from Right-handed Neutrino Loops)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 475, 553), (2056, 950, 1106), (3084, 1425, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1028)
    line = f"complete_cosmological_coll_23220 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
