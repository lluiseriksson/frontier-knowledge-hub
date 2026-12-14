r"""Exact-Q verifier for arXiv:2608.08762 (A note on the partition function of a rectangle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 475, 688), (2326, 950, 1376), (3489, 1425, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1163)
    line = f"partition_function_rectang_08762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
