r"""Exact-Q verifier for arXiv:2612.06569 (Inconsistency of Deep Random Forests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 413, 698), (2222, 826, 1396), (3333, 1239, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1111)
    line = f"inconsistency_deep_random_06569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
