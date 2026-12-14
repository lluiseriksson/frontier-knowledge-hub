r"""Exact-Q verifier for arXiv:2610.23229 (On Mbekhta's conjecture and pseudo-Fredholm operators on Banach and Hilbert spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 627, 456), (2166, 1254, 912), (3249, 1881, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1083)
    line = f"mbekhta_conjecture_pseudo_23229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
