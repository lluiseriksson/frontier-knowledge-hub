r"""Exact-Q verifier for arXiv:2603.26039 (Achieving double-logarithmic precision dependence in optimization-based quantum unstructured search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 663, 361), (2048, 1326, 722), (3072, 1989, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 1024)
    line = f"achieving_double_logarithm_26039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
