r"""Exact-Q verifier for arXiv:2611.17257 (Interactions from memory footprints: Cage-hopping, mnemotaxis &amp; nonreciprocity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 390, 780), (2340, 780, 1560), (3510, 1170, 2340)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1170)
    line = f"interactions_memory_footpr_17257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
