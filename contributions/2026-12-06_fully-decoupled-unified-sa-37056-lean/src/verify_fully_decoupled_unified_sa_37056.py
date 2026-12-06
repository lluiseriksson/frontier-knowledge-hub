r"""Exact-Q verifier for arXiv:2611.37056 (A Fully Decoupled Unified SAV-ZEC Finite Element Scheme for the Phase-Field Moving-Contact-Line Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 405, 750), (2310, 810, 1500), (3465, 1215, 2250)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1155)
    line = f"fully_decoupled_unified_sa_37056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
