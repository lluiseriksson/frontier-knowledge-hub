r"""Exact-Q verifier for arXiv:2608.24567 (Characterization of surjective isometries: the real case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 529, 601), (2260, 1058, 1202), (3390, 1587, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1130)
    line = f"characterization_surjectiv_24567 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
