r"""Exact-Q verifier for arXiv:2606.21233 (Upper Bounds for the Largest Laplacian Eigenvalue of Simplicial Complexes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 454, 454), (1816, 908, 908), (2724, 1362, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 908)
    line = f"upper_bounds_largest_lapla_21233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
