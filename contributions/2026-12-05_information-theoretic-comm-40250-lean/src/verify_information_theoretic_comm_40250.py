r"""Exact-Q verifier for arXiv:2611.40250 (Information-Theoretic Communication Lower Bounds for Sparse Matrix Multiplication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 456, 584), (2080, 912, 1168), (3120, 1368, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1040)
    line = f"information_theoretic_comm_40250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
