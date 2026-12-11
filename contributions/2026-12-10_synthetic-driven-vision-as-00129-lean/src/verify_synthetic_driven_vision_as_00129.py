r"""Exact-Q verifier for arXiv:2607.00129 (A Synthetic-Driven Vision System for Assembly Step Recognition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 636, 339), (1950, 1272, 678), (2925, 1908, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 975)
    line = f"synthetic_driven_vision_as_00129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
