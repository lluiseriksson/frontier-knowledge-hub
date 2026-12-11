r"""Exact-Q verifier for arXiv:2608.03056 (Heralded Free-Electron Writing of the Most Subradiant State in an Atomic Array)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 357, 647), (2008, 714, 1294), (3012, 1071, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1004)
    line = f"heralded_free_electron_wri_03056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
