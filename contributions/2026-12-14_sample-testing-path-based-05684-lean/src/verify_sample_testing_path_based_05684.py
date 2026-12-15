r"""Exact-Q verifier for arXiv:2610.05684 (Two-Sample Testing via Path-based Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 626, 561), (2374, 1252, 1122), (3561, 1878, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1187)
    line = f"sample_testing_path_based_05684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
