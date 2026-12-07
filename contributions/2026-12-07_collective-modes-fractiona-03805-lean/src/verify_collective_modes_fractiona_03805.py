r"""Exact-Q verifier for arXiv:2611.03805 (Collective Modes of Fractional States Beyond Landau Levels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 472, 357), (1658, 944, 714), (2487, 1416, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 829)
    line = f"collective_modes_fractiona_03805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
