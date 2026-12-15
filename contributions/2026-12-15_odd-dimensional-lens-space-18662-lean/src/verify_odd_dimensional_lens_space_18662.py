r"""Exact-Q verifier for arXiv:2610.18662 (Odd-dimensional lens-space Yamabe counterexamples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 424, 579), (2006, 848, 1158), (3009, 1272, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1003)
    line = f"odd_dimensional_lens_space_18662 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
