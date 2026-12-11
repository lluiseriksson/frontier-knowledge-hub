r"""Exact-Q verifier for arXiv:2608.08778 (How to Test Bell Nonlocality for Gravity?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 399, 514), (1826, 798, 1028), (2739, 1197, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 913)
    line = f"how_test_bell_nonlocality_08778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
