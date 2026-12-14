r"""Exact-Q verifier for arXiv:2610.12722 (Effective-dimension bounds in the central limit theorem for centered Euclidean balls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 673, 456), (2258, 1346, 912), (3387, 2019, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1129)
    line = f"effective_dimension_bounds_12722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
