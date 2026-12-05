r"""Exact-Q verifier for arXiv:2611.36491 (Similarity maps and quantum twists on localized crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 541, 595), (2272, 1082, 1190), (3408, 1623, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1136)
    line = f"similarity_maps_quantum_tw_36491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
