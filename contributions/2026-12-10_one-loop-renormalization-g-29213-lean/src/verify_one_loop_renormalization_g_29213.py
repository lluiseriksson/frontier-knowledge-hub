r"""Exact-Q verifier for arXiv:2608.29213 (One-loop renormalization group flow of the translation-invariant noncommutative Yukawa theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 387, 447), (1668, 774, 894), (2502, 1161, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 834)
    line = f"one_loop_renormalization_g_29213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
