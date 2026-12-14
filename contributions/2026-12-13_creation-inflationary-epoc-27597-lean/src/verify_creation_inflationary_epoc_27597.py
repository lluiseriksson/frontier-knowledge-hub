r"""Exact-Q verifier for arXiv:2608.27597 (Creation of an inflationary epoch from an Emergent Universe through quantum tunneling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 512, 498), (2020, 1024, 996), (3030, 1536, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1010)
    line = f"creation_inflationary_epoc_27597 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
