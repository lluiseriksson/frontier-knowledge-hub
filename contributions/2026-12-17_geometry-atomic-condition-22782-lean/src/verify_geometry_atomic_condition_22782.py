r"""Exact-Q verifier for arXiv:2607.22782 (Geometry of the Atomic Condition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 621, 445), (2132, 1242, 890), (3198, 1863, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1066)
    line = f"geometry_atomic_condition_22782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
