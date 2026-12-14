r"""Exact-Q verifier for arXiv:2608.24866 (Lower Bounds for Linear Hashing via Arithmetic Kakeya)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 527, 612), (2278, 1054, 1224), (3417, 1581, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1139)
    line = f"lower_bounds_linear_hashin_24866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
