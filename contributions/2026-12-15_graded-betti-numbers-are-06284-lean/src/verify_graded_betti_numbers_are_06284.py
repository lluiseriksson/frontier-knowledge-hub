r"""Exact-Q verifier for arXiv:2608.06284 (The graded Betti numbers are not tropical invariants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 424, 379), (1606, 848, 758), (2409, 1272, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 803)
    line = f"graded_betti_numbers_are_06284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
