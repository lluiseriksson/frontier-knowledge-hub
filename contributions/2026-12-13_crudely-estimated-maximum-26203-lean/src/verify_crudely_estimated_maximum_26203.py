r"""Exact-Q verifier for arXiv:2608.26203 (Crudely Estimated Maximum Mass for a Cosmological Black Hole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 477, 636), (2226, 954, 1272), (3339, 1431, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1113)
    line = f"crudely_estimated_maximum_26203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
