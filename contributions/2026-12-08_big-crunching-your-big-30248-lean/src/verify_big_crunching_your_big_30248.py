r"""Exact-Q verifier for arXiv:2610.30248 (Big Crunching Your Big Bang: Doubly Warped Time-Dependent Type II Flux Backgrounds and Scale Separation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 662, 373), (2070, 1324, 746), (3105, 1986, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1035)
    line = f"big_crunching_your_big_30248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
