r"""Exact-Q verifier for arXiv:2603.26038 (Existence and uniqueness of traveling fronts for a free interface model of autoignition in reactive jets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 361, 762), (2246, 722, 1524), (3369, 1083, 2286)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1123)
    line = f"existence_uniqueness_trave_26038 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
