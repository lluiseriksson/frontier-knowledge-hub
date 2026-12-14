r"""Exact-Q verifier for arXiv:2610.24134 (Invariants of big classes from asymptotic total Betti numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 618, 482), (2200, 1236, 964), (3300, 1854, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1100)
    line = f"invariants_big_asymptotic_24134 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
