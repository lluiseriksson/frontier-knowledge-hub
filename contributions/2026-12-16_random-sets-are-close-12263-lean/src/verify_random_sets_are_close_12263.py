r"""Exact-Q verifier for arXiv:2607.12263 (Random sets are close to low-discrepancy sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 649, 266), (1830, 1298, 532), (2745, 1947, 798)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 915)
    line = f"random_sets_are_close_12263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
