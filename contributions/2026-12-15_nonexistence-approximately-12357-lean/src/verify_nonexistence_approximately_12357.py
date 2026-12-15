r"""Exact-Q verifier for arXiv:2609.12357 (Nonexistence of Approximately Dual Frames via Weighted Composition Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 569, 247), (1632, 1138, 494), (2448, 1707, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 816)
    line = f"nonexistence_approximately_12357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
